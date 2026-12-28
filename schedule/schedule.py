#!/usr/bin/env python3
"""Read the portable school schedule. This program never starts or claims a job."""

import argparse
from datetime import datetime, time, timedelta
import json
import re
from pathlib import Path
import sys
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

DEFAULT_SCHEDULE = Path(__file__).with_name("school-schedule.json")
CLOCK_TYPES = {"clock", "window"}
ROUTES = {"script", "chat_plan", "api_model", "copilot_plan"}
CARD_FIELDS = ("owner_role", "inputs", "outputs", "receipt_location", "cost_route", "model_level", "cost_estimate")


def parse_instant(value, tz):
    if value is None:
        return datetime.now(tz)
    result = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if result.tzinfo is None:
        raise ValueError("Use an ISO timestamp with an offset, for example 2026-12-04T14:20:00-05:00")
    return result.astimezone(tz)


def load_schedule(path):
    data = json.loads(Path(path).read_text())
    errors = []
    if data.get("schema_version") != 1:
        errors.append("schema_version must be 1")
    try:
        ZoneInfo(data["timezone"])
    except ZoneInfoNotFoundError:
        errors.append("Timezone data unavailable: use a system IANA database or install the Python tzdata package")
    except (KeyError, ValueError):
        errors.append("timezone must be an IANA timezone")
    seen = set()
    required = {"id", "title", "loop", "trigger", "eastern_cadence", "dependencies",
                "skill_urls", "capabilities", "completion_evidence", "status",
                "startup_instructions", "catch_up", "idempotency", *CARD_FIELDS}
    for job in data.get("jobs", []):
        label = job.get("id", "<missing id>")
        missing = required - job.keys()
        if missing:
            errors.append(f"{label}: missing {', '.join(sorted(missing))}")
        if label in seen:
            errors.append(f"duplicate job id: {label}")
        seen.add(label)
        if job.get("loop") not in (1, 2, 3):
            errors.append(f"{label}: loop must be 1, 2 or 3")
        trigger = job.get("trigger", {})
        if trigger.get("type") not in CLOCK_TYPES | {"user_action", "event", "off"}:
            errors.append(f"{label}: invalid trigger type")
        if trigger.get("action") == "folded":
            target = next((j for j in data.get("jobs", []) if j.get("id") == trigger.get("folded_into")), None)
            if trigger.get("type") != "off" or not target or target.get("trigger", {}).get("type") not in CLOCK_TYPES:
                errors.append(f"{label}: a folded job must be off and name the clock job it runs inside as folded_into")
        if trigger.get("type") in CLOCK_TYPES:
            days = trigger.get("days", [])
            if not days or any(type(d) is not int or d not in range(1, 8) for d in days):
                errors.append(f"{label}: days must use ISO weekdays 1 to 7")
            fields = ("time",) if trigger["type"] == "clock" else ("start", "end")
            for field in fields:
                try:
                    value = trigger[field]
                    parsed = time.fromisoformat(value)
                    if len(value) != 5 or parsed.tzinfo is not None:
                        raise ValueError()
                except (KeyError, ValueError, TypeError):
                    errors.append(f"{label}: {field} must be HH:MM")
            if trigger["type"] == "window" and trigger.get("end", "") <= trigger.get("start", ""):
                errors.append(f"{label}: window end must follow start on the same day")
            week = trigger.get("week_of_month")
            if week is not None and (type(week) is not int or week not in range(1, 6)):
                errors.append(f"{label}: week_of_month must be 1 to 5")
        route = job.get("cost_route", {})
        if not isinstance(route, dict) or route.get("now") not in ROUTES:
            errors.append(f"{label}: cost_route.now must be one of {', '.join(sorted(ROUTES))}")
        for field in ("inputs", "outputs"):
            if field in job and (not isinstance(job[field], list) or not job[field]):
                errors.append(f"{label}: {field} must be a non-empty list")
        estimate = job.get("cost_estimate", "")
        if "$" in estimate and not re.search(r"\b\d{4}-\d{2}-\d{2}\b", estimate):
            errors.append(f"{label}: a dollar cost_estimate needs the date its prices were read")
        status = job.get("status", {})
        verified = status.get("runtime_verified")
        if type(verified) is not bool:
            errors.append(f"{label}: status.runtime_verified must be boolean")
        elif verified != (status.get("state") == "trigger_and_output_verified"):
            errors.append(f"{label}: verified runtime requires trigger_and_output_verified state and evidence")
        receipt_contract = job.get("receipt_contract")
        if receipt_contract is not None and (
                not isinstance(receipt_contract, dict)
                or not receipt_contract.get("empty_pass")
                or not receipt_contract.get("posted_batch")):
            errors.append(f"{label}: receipt_contract needs empty_pass and posted_batch rules")
        for source in job.get("skill_urls", []):
            if not source.get("url", "").startswith("https://github.com/"):
                errors.append(f"{label}: skill URL must be a GitHub URL")
    if not data.get("jobs"):
        errors.append("jobs must not be empty")
    if errors:
        raise ValueError("Schedule invalid:\n" + "\n".join(errors))
    return data


def load_calendar(path):
    if not path:
        return {}
    calendar = json.loads(Path(path).read_text())
    dates = calendar.get("dates", {})
    if not isinstance(dates, dict):
        raise ValueError("calendar dates must map YYYY-MM-DD to true or false")
    for date, enabled in dates.items():
        datetime.strptime(date, "%Y-%m-%d")
        if type(enabled) is not bool:
            raise ValueError(f"calendar {date}: expected true or false")
    return dates


def occurrence(job, day, tz, calendar):
    trigger = job["trigger"]
    if trigger["type"] not in CLOCK_TYPES or day.isoweekday() not in trigger["days"]:
        return None
    if trigger.get("week_of_month") and (day.day - 1) // 7 + 1 != trigger["week_of_month"]:
        return None
    school_day = calendar.get(day.isoformat())
    if trigger.get("school_day_required") and school_day is False:
        return None
    hhmm = trigger.get("time", trigger.get("start"))
    scheduled = datetime.combine(day, time.fromisoformat(hhmm), tz)
    result = {
        "id": job["id"], "title": job["title"], "loop": job["loop"],
        "occurrence_id": f"{job['id']}:{day.isoformat()}:{hhmm}",
        "scheduled_for": scheduled.isoformat(),
        "trigger_action": trigger.get("action", "inspect"),
        "calendar_status": ("verified_school_day" if school_day is True else "needs_school_calendar_check")
            if trigger.get("school_day_required") else "not_required",
        "status": job["status"]["state"],
        "completion": "unknown; inspect the existing private run record",
        "action": "inspect only; no executor claimed or started",
    }
    if trigger["type"] == "window":
        result["window_ends"] = datetime.combine(day, time.fromisoformat(trigger["end"]), tz).isoformat()
        result["window_note"] = "One window, not a polling interval or an instruction to replay timer ticks"
    return result


def scheduled_occurrences(data, start, end, calendar):
    tz = ZoneInfo(data["timezone"])
    day = start.astimezone(tz).date()
    last = end.astimezone(tz).date()
    result = []
    while day <= last:
        for job in data["jobs"]:
            item = occurrence(job, day, tz, calendar)
            if item and start <= datetime.fromisoformat(item["scheduled_for"]) <= end:
                result.append(item)
        day += timedelta(days=1)
    return sorted(result, key=lambda item: (item["scheduled_for"], item["id"]))


def render_occurrences(items):
    if not items:
        return "No clock candidates in this range. Event and requested jobs have no automatic due time."
    rows = []
    for item in items:
        suffix = f" through {item['window_ends']}" if "window_ends" in item else ""
        rows.append(f"{item['scheduled_for']}{suffix} | Loop {item['loop']} | {item['id']} | {item['trigger_action']} | {item['calendar_status']}")
    rows.append("Candidates only. Completion and executor ownership require the existing private records.")
    return "\n".join(rows)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schedule", type=Path, default=DEFAULT_SCHEDULE)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("validate", help="validate the inventory without contacting any service")
    sub.add_parser("list", help="list all clock and event jobs")
    show = sub.add_parser("show", help="show one job including copyable startup instructions")
    show.add_argument("id")
    for name in ("due", "next"):
        command = sub.add_parser(name, help="inspect clock candidates; never start work")
        command.add_argument("--at", help="offset-aware ISO timestamp; defaults to now")
        command.add_argument("--calendar", type=Path, help="private JSON date verification; never saved by this tool")
        command.add_argument("--json", action="store_true")
        if name == "due":
            command.add_argument("--since", help="offset-aware ISO timestamp; defaults to local midnight")
        else:
            command.add_argument("--days", type=int, default=14, help="search horizon, 1 to 366 days")
            command.add_argument("--limit", type=int, default=13, help="maximum upcoming clock occurrences")
    args = parser.parse_args(argv)
    try:
        data = load_schedule(args.schedule)
        if args.command == "validate":
            print(f"Valid: {len(data['jobs'])} jobs; {data['timezone']}; read-only inventory")
        elif args.command == "list":
            for job in data["jobs"]:
                print(f"{job['id']} | Loop {job['loop']} | {job['eastern_cadence']} | {job['status']['state']}")
        elif args.command == "show":
            job = next((j for j in data["jobs"] if j["id"] == args.id), None)
            if job is None:
                raise ValueError(f"Unknown job: {args.id}")
            print(json.dumps(job, indent=2, ensure_ascii=False))
        else:
            tz = ZoneInfo(data["timezone"])
            now = parse_instant(args.at, tz)
            calendar = load_calendar(args.calendar)
            if args.command == "due":
                start = parse_instant(args.since, tz) if args.since else datetime.combine(now.date(), time.min, tz)
                if start > now:
                    raise ValueError("--since must not be after --at")
                if now - start > timedelta(days=366):
                    raise ValueError("inspect at most 366 days at a time")
                items = scheduled_occurrences(data, start, now, calendar)
            else:
                if not 1 <= args.days <= 366 or args.limit < 1:
                    raise ValueError("--days must be 1 to 366 and --limit must be positive")
                # A window already open remains a candidate until its end.
                items = scheduled_occurrences(data, datetime.combine(now.date(), time.min, tz), now + timedelta(days=args.days), calendar)
                items = [i for i in items if datetime.fromisoformat(i.get("window_ends", i["scheduled_for"])) >= now][:args.limit]
            print(json.dumps({"at": now.isoformat(), "timezone": data["timezone"],
                              "meaning": "scheduled candidates, not missed jobs or verified execution",
                              "event_jobs": [j["id"] for j in data["jobs"] if j["trigger"]["type"] not in CLOCK_TYPES],
                              "occurrences": items}, indent=2) if args.json else render_occurrences(items))
        return 0
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as error:
        print(str(error), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
