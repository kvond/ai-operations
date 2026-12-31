"""Behavior checks for timing and manual boundaries; no school data or services."""

from datetime import datetime
import json
import importlib.util
from pathlib import Path
import unittest
from unittest.mock import patch
from zoneinfo import ZoneInfo

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("portable_school_schedule", Path(__file__).with_name("schedule.py"))
sched = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(sched)
TZ = ZoneInfo("America/New_York")


class ScheduleTiming(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = sched.load_schedule(sched.DEFAULT_SCHEDULE)

    def items(self, start, end, calendar=None):
        return sched.scheduled_occurrences(self.data, sched.parse_instant(start, TZ),
                                           sched.parse_instant(end, TZ), calendar or {})

    def test_job_count_manual_off_and_folded(self):
        self.assertEqual(len(self.data["jobs"]), 19)
        manual = {j["id"] for j in self.data["jobs"] if j["trigger"]["type"] not in sched.CLOCK_TYPES | {"off"}}
        self.assertEqual(manual, {"agenda_notes"})
        off = {j["id"] for j in self.data["jobs"] if j["trigger"]["type"] == "off"}
        self.assertEqual(off, {"after_school_brief", "nightly_maintenance", "weekly_review"})  # dropped 2026-12-09; two folded 2026-12-10
        folded = {j["id"]: j["trigger"]["folded_into"] for j in self.data["jobs"] if j["trigger"].get("action") == "folded"}
        self.assertEqual(folded, {"nightly_maintenance": "overnight_review", "weekly_review": "overnight_review"})

    def test_eastern_dst_uses_local_wall_clock(self):
        winter = self.items("2026-12-04T00:00:00-05:00", "2026-12-04T23:59:00-05:00")
        summer = self.items("2026-07-06T00:00:00-04:00", "2026-07-06T23:59:00-04:00")
        self.assertEqual(next(i for i in winter if i["id"] == "morning_brief")["scheduled_for"], "2026-12-04T04:30:00-05:00")
        self.assertEqual(next(i for i in summer if i["id"] == "morning_brief")["scheduled_for"], "2026-07-06T04:30:00-04:00")

    def test_verified_closure_suppresses_school_jobs_only(self):
        items = self.items("2026-12-25T00:00:00-05:00", "2026-12-25T23:59:00-05:00", {"2026-12-25": False})
        # Katherine, 2026-12-10: "students might turn in work tonight so even if no school I want it to run":
        # the Loop 2 cloud run's five jobs run on a weekday with no school; the Chrome steps do not.
        # Dec 25, 2026 is a Friday; the School Workflow Review runs Sunday through Thursday only (Katherine, 2026-12-21: "Sun to Thu only").
        self.assertEqual([i["id"] for i in items],
                         ["class_growth_summary", "intake_sweep", "revision_papers_biology", "revision_papers_slides",
                          "scan_growth_check", "schoology_api_post_morning", "schoology_api_post_backup"])
        for i in items[:5]:
            self.assertEqual(i["calendar_status"], "not_required")
            self.assertIn("Weekdays with no school still run", {j["id"]: j for j in self.data["jobs"]}[i["id"]]["startup_instructions"][0])

    def test_unknown_school_calendar_is_not_verified(self):
        unknown = self.items("2026-12-04T04:00:00-05:00", "2026-12-04T05:00:00-05:00")
        known = self.items("2026-12-04T04:00:00-05:00", "2026-12-04T05:00:00-05:00", {"2026-12-04": True})
        self.assertEqual(unknown[0]["calendar_status"], "needs_school_calendar_check")
        self.assertEqual(known[0]["calendar_status"], "verified_school_day")

    def test_agenda_never_becomes_a_clock_candidate(self):
        ids = {i["id"] for i in self.items("2026-12-04T00:00:00-05:00", "2026-12-11T23:59:00-05:00")}
        self.assertNotIn("agenda_notes", ids)

    def test_schoology_run_follows_the_cloud_run_with_no_go_tap(self):
        # Katherine, 2026-12-10: the cloud does the work, UD Chrome only the Schoology step, after the cloud run.
        # Katherine, 2026-12-21: "change the time to 2:15 and the notes to 2:30 so Im still at school".
        friday = self.items("2026-12-04T14:00:00-05:00", "2026-12-04T15:00:00-05:00")
        run = [i for i in friday if i["id"] == "schoology_chrome_run"]
        self.assertEqual(len(run), 1)
        self.assertEqual(run[0]["scheduled_for"], "2026-12-04T14:35:00-05:00")
        self.assertEqual(run[0]["trigger_action"], "chrome_run")
        saturday = self.items("2026-12-05T00:00:00-05:00", "2026-12-05T23:59:00-05:00")
        self.assertNotIn("schoology_chrome_run", {i["id"] for i in saturday})

    def test_existing_schoology_timer_windows_and_receipts_are_distinct(self):
        jobs = {j["id"]: j for j in self.data["jobs"]}
        morning = jobs["schoology_api_post_morning"]
        backup = jobs["schoology_api_post_backup"]
        self.assertEqual((morning["trigger"]["type"], morning["trigger"]["start"], morning["trigger"]["end"]),
                         ("window", "07:00", "08:00"))
        self.assertEqual((backup["trigger"]["type"], backup["trigger"]["start"], backup["trigger"]["end"]),
                         ("window", "15:00", "15:30"))
        self.assertFalse(morning["trigger"]["school_day_required"])
        self.assertTrue(morning["status"]["runtime_verified"])
        self.assertEqual(morning["status"]["state"], "trigger_and_output_verified")
        self.assertIn("Last run date", morning["receipt_contract"]["empty_pass"])
        self.assertIn("Posted log", morning["receipt_contract"]["posted_batch"])
        self.assertIn("Batch ID", morning["receipt_contract"]["posted_batch"])
        for job_id, start, end in (
                ("schoology_api_post_morning", "2026-12-23T07:00:00-05:00", "2026-12-23T08:00:00-05:00"),
                ("schoology_api_post_backup", "2026-12-23T15:00:00-05:00", "2026-12-23T15:30:00-05:00")):
            occurrence = next(i for i in self.items(start, end) if i["id"] == job_id)
            self.assertEqual(occurrence["scheduled_for"], start)
            self.assertEqual(occurrence["action"], "inspect only; no executor claimed or started")

    def test_schoology_timer_is_only_score_poster(self):
        jobs = {j["id"]: j for j in self.data["jobs"]}
        closure = jobs["schoology_chrome_run"]
        timer = jobs["schoology_api_post_morning"]
        backup = jobs["schoology_api_post_backup"]
        instructions = " ".join(closure["startup_instructions"])
        self.assertIn("only score poster", instructions)
        self.assertIn("do not score, import", instructions)
        self.assertIn("stage nothing except that day's due-date zeros", instructions)
        self.assertNotIn("posts a Ready batch", instructions)
        self.assertIn("remain pending until the next authorized closure", self.data["runtime_policy"]["run_order"]["shortcut_rule"])
        self.assertIn("sole score poster", closure["idempotency"])
        self.assertIn("timer receipts", closure["receipt_location"])
        self.assertNotIn("posts what the 7 AM timer has not", (HERE / "render_map.py").read_text())
        self.assertIn("No alternate score writer", timer["cost_route"]["fallback"])
        self.assertIn("No alternate score writer", backup["cost_route"]["fallback"])

    def test_active_map_ownership_due_dates_and_notes_serialization(self):
        pieces = json.loads((HERE / "map-pieces.json").read_text())
        loop2 = next(group for group in pieces["groups"] if group["id"] == "loop2")
        closure = next(piece for piece in loop2["pieces"] if piece["id"] == "import")
        self.assertEqual(closure["job_id"], "schoology_chrome_run")
        self.assertIn("never scores, imports or posts grades", closure["summary"])
        self.assertIn("stages one thing only", closure["summary"])
        self.assertNotIn("import existing Ready batches", closure["summary"])
        self.assertIn("independent 3:00–3:30 PM backup", closure["summary"])
        self.assertIn("gradebook readback", closure["summary"])
        self.assertIn("same Batch ID", closure["summary"])

        grades = next(piece for piece in loop2["pieces"] if piece["id"] == "lhgrades")
        self.assertIn("API timer alone posts eligible Ready batches", grades["summary"])
        self.assertIn("from Cycle 10 on they are part of the combined cycle assignment score",
                      grades["summary"])
        self.assertNotIn("imported in UD Chrome", grades["summary"])

        due_dates = next(row for row in pieces["retired_jobs"]
                         if row[0] == "3 PM Agenda and Schoology due dates")
        # Katherine, 2026-12-28: agenda notes "by 2:30 pm" to Claude Duet.
        self.assertIn("Katherine dictates agenda notes to Claude Duet, the only agenda-notes writer, right after each class and by 2:30 PM", due_dates[1])
        self.assertIn("2:35 PM browser-only closure", due_dates[1])
        self.assertNotIn("morning Chrome", due_dates[1])

        jobs = {job["id"]: job for job in self.data["jobs"]}
        for job_id in ("biology_lesson_notes", "friday_grade_letter"):
            job = jobs[job_id]
            gate = " ".join([job["trigger"]["started_by"], *job["startup_instructions"]])
            self.assertIn("wait until it is finished", gate)
            self.assertIn("Never overlap", gate)
            self.assertTrue(any("schoology_chrome_run must have a finished Runs receipt" in dep
                                for dep in job["dependencies"]))
        self.assertIn("only grades posted by the 7 AM API timer",
                      " ".join(jobs["biology_lesson_notes"]["dependencies"]))
        self.assertIn("do not wait for or include the independent afternoon backup",
                      " ".join(jobs["biology_lesson_notes"]["dependencies"]))

    def test_openai_owns_preflight_and_two_week_preparation(self):
        prep = next(j for j in self.data["jobs"] if j["id"] == "two_week_prep")
        self.assertEqual(prep["owner_role"], "OpenAI Astra (GPT-6.3; current pick)")
        self.assertEqual(prep["tracks"]["openai"], "runs")
        self.assertEqual(prep["tracks"]["school_claude"], "none")
        self.assertIn("OpenAI Astra", (HERE.parent / "OPERATING_MAP.md").read_text())

    def test_parent_prompts_remain_distinct_from_execution(self):
        monday = self.items("2026-12-07T14:00:00-05:00", "2026-12-07T15:00:00-05:00")
        friday = self.items("2026-12-04T14:00:00-05:00", "2026-12-04T15:00:00-05:00")
        self.assertEqual(next(i for i in monday if i["id"] == "biology_lesson_notes")["trigger_action"], "notes_on_own")
        self.assertEqual(next(i for i in friday if i["id"] == "friday_grade_letter")["trigger_action"], "draft_for_approval")
        self.assertNotIn("biology_lesson_notes", {i["id"] for i in friday})

    def test_relay_order_matches_readme_and_map(self):
        import re
        data = json.loads((HERE / "school-schedule.json").read_text())
        names = [x["name"] for x in data["runtime_policy"]["designated_ai"]["order"]]
        readme = (HERE / "executors" / "README.md").read_text()
        listed = re.findall(r"^\d\. (.+)$", readme.split("### Default order")[1].split("These are her labels")[0], re.M)
        self.assertEqual(listed, names)
        mermaid = (HERE / "relay-map.mmd").read_text().strip()
        self.assertIn(mermaid, readme)
        self.assertIn(mermaid, (HERE.parent / "SYSTEM_MAP.md").read_text())

    def test_no_go_tap_and_reply_gate_kept_for_parent_notes(self):
        data = json.loads((HERE / "school-schedule.json").read_text())
        jobs = {j["id"]: j for j in data["jobs"]}
        self.assertEqual(jobs["schoology_chrome_run"]["trigger"]["action"], "chrome_run")
        self.assertEqual(jobs["biology_lesson_notes"]["trigger"]["action"], "notes_on_own")
        # Katherine, 2026-12-05: the Friday letter starts on its own and stops at drafts for her approval.
        self.assertEqual(jobs["friday_grade_letter"]["trigger"]["action"], "draft_for_approval")

    def test_ledger_is_the_grading_checklist(self):
        data = json.loads((HERE / "school-schedule.json").read_text())
        ledger = data["runtime_policy"]["ledger"]
        self.assertEqual(ledger["name"], "Runs tab of the Grading Checklist")
        self.assertIn("1zVoobX67XPmDHgcYsgVNZirg__jBiYAjATqA0OIDVrI", ledger["url"])

    def test_two_paper_lanes_at_same_time_and_single_feedback_window(self):
        morning = self.items("2026-12-04T06:00:00-05:00", "2026-12-04T07:00:00-05:00")
        papers = [i for i in morning if i["id"].startswith("revision_papers_")]
        self.assertEqual(len(papers), 2)
        self.assertTrue(all(i["scheduled_for"] == "2026-12-04T06:30:00-05:00" for i in papers))
        items = self.items("2026-12-04T14:00:00-05:00", "2026-12-04T15:30:00-05:00")
        window = [i for i in items if i["id"] == "lesson_host_dismissal_feedback"]
        self.assertEqual(len(window), 1)
        self.assertEqual(window[0]["window_ends"], "2026-12-04T14:59:00-05:00")

    def test_saturday_has_no_schoolday_jobs_and_no_review(self):
        # Katherine, 2026-12-21: "Sun to Thu only".
        items = self.items("2026-12-12T00:00:00-05:00", "2026-12-12T23:59:00-05:00")
        self.assertEqual([i["id"] for i in items], [])
        sunday = self.items("2026-12-13T00:00:00-05:00", "2026-12-13T23:59:00-05:00")
        # Katherine, 2026-12-28: "Draft it as designed" (the Sunday morning Copilot review).
        self.assertEqual([i["id"] for i in sunday], ["copilot_system_review", "overnight_review"])

    def test_savings_scan_is_gone(self):
        # Katherine, 2026-12-28: "Savings scan can be deleted"
        self.assertNotIn("savings_scan", {j["id"] for j in self.data["jobs"]})
        self.assertFalse((HERE / "jobs" / "savings_scan.md").exists())

    def test_week_of_month_runs_in_that_week_only(self):
        job = json.loads(json.dumps(next(j for j in self.data["jobs"] if j["id"] == "overnight_review")))
        job.update(id="monthly_example")
        job["trigger"].update(days=[6], week_of_month=1, time="07:47")
        month = sched.scheduled_occurrences({**self.data, "jobs": [job]}, sched.parse_instant("2027-01-01T00:00:00-05:00", TZ),
                                            sched.parse_instant("2027-01-31T23:59:00-05:00", TZ), {})
        self.assertEqual([i["scheduled_for"] for i in month], ["2027-01-02T07:47:00-05:00"])

    def test_overnight_review_is_the_one_loop3_night_run(self):
        # Katherine, 2026-12-10: "Yes, build it"
        job = next(j for j in self.data["jobs"] if j["id"] == "overnight_review")
        self.assertEqual((job["trigger"]["time"], job["trigger"]["days"]), ("23:00", [1, 2, 3, 4, 7]))
        self.assertTrue(any(s.startswith("Part C, Sundays only") for s in job["startup_instructions"]))
        self.assertEqual(job["tracks"], {"school_claude": "none", "cloud": "runs"})
        self.assertIn("LAST NIGHT (<weekday> <Mon> <day>):", " ".join(job["startup_instructions"]))
        brief = next(j for j in self.data["jobs"] if j["id"] == "morning_brief")
        self.assertIn("overnight_review Runs row", " ".join(brief["startup_instructions"]))

    def test_schedule_says_the_overnight_review_starts_by_itself(self):
        # Katherine, 2026-12-18: "you did not put this information on my schoology schedule!!!! for loop3 to be told to run or if its automatic"
        page = (HERE / "phone-map.html").read_text()
        self.assertIn("Automatic: starts by itself Sunday through Thursday nights at 11:07 PM", page)
        self.assertNotIn("Automatic:", page.split('"id": "morning_brief"')[1].split('"id":')[0])

    def test_preflight_and_overnight_review_require_the_same_three_checks(self):
        jobs = {j["id"]: j for j in self.data["jobs"]}
        prep = jobs["two_week_prep"]
        night = jobs["overnight_review"]
        self.assertEqual((prep["trigger"]["time"], prep["trigger"]["days"]), ("15:00", [4]))
        for job, target in ((prep, "21-instructional-quality.md"), (night, "#preflight-evidence")):
            self.assertTrue(any(item["url"].endswith(target) for item in job["skill_urls"]))
            instructions = " ".join(job["startup_instructions"])
            for review in ("visuals", "simulations", "conceptual sequencing"):
                self.assertIn(review, instructions)
            self.assertIn("unresolved counts", " ".join(job["completion_evidence"]))
        steps = prep["startup_instructions"]
        self.assertLess(next(i for i, s in enumerate(steps) if "routing-only" in s),
                        next(i for i, s in enumerate(steps) if "then claim" in s))
        self.assertIn("three results per lesson", " ".join(prep["completion_evidence"]))
        self.assertTrue(any(s.startswith("Part B,") and "two_week_prep" in s
                            for s in night["startup_instructions"]))
        self.assertIn("Part B preflight gaps", " ".join(night["completion_evidence"]))

    def test_folded_job_must_name_a_clock_job(self):
        import copy, tempfile
        data = copy.deepcopy(self.data)
        next(j for j in data["jobs"] if j["id"] == "weekly_review")["trigger"]["folded_into"] = "agenda_notes"
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
            json.dump(data, f)
        with self.assertRaisesRegex(ValueError, "folded"):
            sched.load_schedule(f.name)

    def test_every_job_has_a_part_card(self):
        for job in self.data["jobs"]:
            for field in sched.CARD_FIELDS:
                self.assertTrue(job[field], f"{job['id']} {field}")
            self.assertIn(job["cost_route"]["now"], sched.ROUTES)
        timer = next(j for j in self.data["jobs"] if j["id"] == "lesson_host_dismissal_feedback")
        self.assertEqual(timer["cost_route"]["now"], "script")

    def test_card_fields_are_checked(self):
        import copy, tempfile
        bad = copy.deepcopy(self.data)
        bad["jobs"][0]["cost_route"]["now"] = "cheap"
        bad["jobs"][1]["cost_estimate"] = "$3 a month"
        del bad["jobs"][2]["owner_role"]
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
            json.dump(bad, f)
        with self.assertRaises(ValueError) as err:
            sched.load_schedule(f.name)
        Path(f.name).unlink()
        self.assertIn("cost_route.now", str(err.exception))
        self.assertIn("date its prices were read", str(err.exception))
        self.assertIn("missing owner_role", str(err.exception))

    def test_ledger_has_the_runs_tab_columns(self):
        columns = self.data["runtime_policy"]["ledger"]["columns"]
        self.assertEqual(len(columns), 22)
        self.assertEqual(columns[-2:], ["Route", "Estimated cost"])

    def test_offset_required_and_utc_normalized(self):
        with self.assertRaises(ValueError):
            sched.parse_instant("2026-12-04T14:20:00", TZ)
        self.assertEqual(sched.parse_instant("2026-12-04T19:20:00Z", TZ).isoformat(), "2026-12-04T14:20:00-05:00")

    def test_missing_timezone_database_has_portable_setup_guidance(self):
        with patch.object(sched, "ZoneInfo", side_effect=sched.ZoneInfoNotFoundError("missing")):
            with self.assertRaisesRegex(ValueError, "tzdata"):
                sched.load_schedule(sched.DEFAULT_SCHEDULE)


    def test_legacy_codex_backups_cannot_be_used_as_startup_prompts(self):
        legacy = json.loads((HERE.parent / "ai-ops/worker-registry/school-daily-tasks.json").read_text())
        self.assertTrue(legacy["historical_only"])
        self.assertEqual(legacy["native_scheduler_state"], "unverified")
        self.assertEqual(legacy["runtime_entry_point"], "schedule/START_HERE.md")
        historical_ids = {t["automation_id"] for t in legacy["tasks"]}
        maintained_ids = {j["id"] for j in self.data["jobs"]}
        self.assertEqual(historical_ids, {
            "morning-roster-check-and-submission-tidy",
            "morning-student-feedback-and-print-checklist",
        })
        self.assertTrue(historical_ids.isdisjoint(maintained_ids))
        active_paths = [
            HERE / "START_HERE.md", HERE / "README.md", HERE / "executors/README.md",
            HERE / "school-schedule.json", HERE.parent / "AGENTS.md",
            HERE.parent / "OPERATING_MAP.md", HERE.parent / "SYSTEM_MAP.md",
            *sorted((HERE / "jobs").glob("*.md")),
        ]
        for task in legacy["tasks"]:
            self.assertNotIn("prompt_file", task)
            self.assertFalse(task["activate_replacement"])
            self.assertTrue(set(task["maintained_replacement_job_ids"]) <= maintained_ids)
            for path in active_paths:
                with self.subTest(path=path.name, task=task["automation_id"]):
                    text = path.read_text()
                    self.assertNotIn(task["historical_prompt_file"], text)
                    self.assertNotIn("https://chatgpt.com/space/", text)

    def test_startup_distinguishes_friday_from_mon_wed_notes(self):
        text = (HERE / "START_HERE.md").read_text()
        self.assertEqual(text.count("Friday grade letters draft"), 2)
        self.assertEqual(text.count("enter nothing until I approve"), 2)
        self.assertEqual(text.count("Mon/Wed lesson notes start on their own and find that"), 2)
        scheduler_prompt = text.split("## Reconcile an actual scheduler", 1)[1]
        self.assertIn("Preserve paused jobs", scheduler_prompt)
        self.assertIn("authorization to resume that job", scheduler_prompt)

    def test_maintained_claim_instructions_stop_on_uncertain_exclusivity(self):
        executor = (HERE / "executors/README.md").read_text()
        self.assertIn("Sheets write-and-reread is evidence, not an atomic lock", executor)
        self.assertIn("do not try another route or start another worker", executor)
        self.assertEqual(executor.count("verify exclusive ownership under [Rule 1 above]"), 2)
        manifest = self.data["runtime_policy"]["handoff"]
        self.assertIn("does not establish exclusive ownership", manifest)
        for job in self.data["jobs"]:
            if job["trigger"]["type"] == "off":
                continue  # an off job runs nothing, so it makes no live write
            startup = " ".join(job["startup_instructions"])
            with self.subTest(job=job["id"]):
                self.assertIn("hold any live write whose exclusive ownership cannot be verified", startup)


class Tracks(unittest.TestCase):
    """Which AI does each job, and what happens when one is out."""

    @classmethod
    def setUpClass(cls):
        import copy, sys
        sys.path.insert(0, str(HERE))
        import tracks, phone_map
        cls.tracks, cls.phone_map, cls.copy = tracks, phone_map, copy
        cls.data = sched.load_schedule(sched.DEFAULT_SCHEDULE)
        cls.jobs = {j["id"]: j for j in cls.data["jobs"]}

    def test_tracks_match_executor_files_and_routines(self):
        self.assertEqual(self.tracks.check(self.data), [])
        routines = self.tracks.saved_routines()
        self.assertEqual(routines["overnight_review"], "Overnight review (11 PM)")
        self.assertNotIn("nightly_maintenance", routines)  # folded into overnight_review, 2026-12-10
        # Katherine, 2026-12-10: the Loop 2 work is one cloud routine, loop 2 grading; UD Chrome keeps the Schoology step.
        cloud = ["intake_sweep", "revision_papers_biology", "revision_papers_slides", "scan_growth_check",
                 "class_growth_summary"]  # Katherine, 2026-12-28: "claude duet should automate this"
        # Katherine, 2026-12-15: "yes pause the Claude Thursday prep routine"; her OpenAI task runs two_week_prep.
        self.assertNotIn("two_week_prep", routines)
        self.assertEqual(len(routines), 7)
        self.assertEqual({routines[j] for j in cloud}, {"loop 2 grading"})
        loop2 = {j["id"] for j in self.data["jobs"] if j["loop"] == 2}
        self.assertEqual(loop2 & set(routines), set(cloud))
        self.assertNotIn("intake_sweep", self.tracks.executor_bullet("school-claude.md", "Natural fit"))
        self.assertIn("intake_sweep", self.tracks.executor_bullet("duet.md", "Natural fit"))

    def test_thursday_prep_runs_on_her_openai_task(self):
        # Katherine, 2026-12-15: "Loop 1 is now set to run through open ai on its schedule".
        job = self.jobs["two_week_prep"]
        self.assertEqual(job["tracks"], {"school_claude": "none", "cloud": "none", "openai": "runs"})
        for school_on in (True, False):
            for cloud_on in (True, False):
                self.assertEqual(self.tracks.outcome(job, school_on, cloud_on)[0], "runs")
        self.assertNotIn("two_week_prep", self.tracks.executor_bullet("duet.md", "Natural fit"))
        bad = self.copy.deepcopy(self.data)
        next(j for j in bad["jobs"] if j["id"] == "two_week_prep")["tracks"]["openai"] = "sometimes"
        self.assertTrue(any("bad openai" in p for p in self.tracks.check(bad)))

    def test_drift_is_caught(self):
        data = self.copy.deepcopy(self.data)
        for j in data["jobs"]:
            if j["id"] == "schoology_chrome_run":
                j["tracks"]["school_claude"] = "none"
        self.assertTrue(any("schoology_chrome_run" in p for p in self.tracks.check(data)))
        self.assertTrue(self.tracks.check(self.data, {**self.tracks.saved_routines(), "gone_job": "Old"}))

    def test_chrome_jobs_wait_without_school_claude(self):
        o = self.tracks.outcome
        self.assertEqual(o(self.jobs["schoology_chrome_run"], False, True)[0], "waits")
        self.assertEqual(o(self.jobs["schoology_chrome_run"], True, False)[0], "runs")
        # The intake is the cloud run's since 2026-12-10.
        self.assertEqual(o(self.jobs["intake_sweep"], False, True)[0], "runs")
        self.assertEqual(o(self.jobs["intake_sweep"], True, False)[0], "waits")
        self.assertEqual(o(self.jobs["friday_grade_letter"], False, True)[0], "waits")
        self.assertEqual(o(self.jobs["lesson_host_dismissal_feedback"], False, False)[0], "runs")
        self.assertEqual(o(self.jobs["morning_brief"], True, False)[0], "waits")
        # School Claude does the whole Mon/Wed and Friday notes jobs (Katherine, 2026-12-09: all of Loop 2).
        self.assertEqual(o(self.jobs["biology_lesson_notes"], True, False)[0], "runs")
        self.assertEqual(o(self.jobs["biology_lesson_notes"], False, True)[0], "waits")
        self.assertEqual(o(self.jobs["friday_grade_letter"], True, False)[0], "runs")

    def test_with_both_on_only_unset_jobs_fail_to_run(self):
        states = {r["id"]: r["outcomes"]["both"]["state"] for r in self.tracks.plan(self.data)}
        self.assertEqual({k for k, v in states.items() if v in ("waits", "part")}, set())
        self.assertEqual({k for k, v in states.items() if v == "unset"}, {"after_school_brief", "nightly_maintenance", "weekly_review"})

    def test_loop2_work_is_the_cloud_run(self):
        # Katherine, 2026-12-10: "redesign Loop 2 so the cloud does the work and the Claude extension (UD Chrome)
        # does only the Schoology step"; "the district allows Red Clay student data in my UD Claude account"; "approve".
        ro = self.data["runtime_policy"]["run_order"]
        cloud = ro["cloud_run"]
        # Katherine, 2026-12-22: Sonnet 5.6 for scheduled work, Opus only for complex failures or architectural changes.
        self.assertEqual((cloud["routine"], cloud["time"], cloud["model"]), ("loop 2 grading", "06:30", "Sonnet 5.6"))
        self.assertEqual(cloud["steps"], ["intake_sweep", "revision_papers_biology", "revision_papers_slides", "scan_growth_check",
                                          "class_growth_summary"])
        self.assertEqual(cloud["steps"][-1], "class_growth_summary")
        for job_id in cloud["steps"]:
            job = self.jobs[job_id]
            self.assertEqual(job["tracks"], {"school_claude": "none", "cloud": "runs"})
            self.assertEqual(job["trigger"]["time"], "06:30")
            self.assertEqual(self.tracks.outcome(job, True, False)[0], "waits")
            self.assertIn(job_id, self.tracks.executor_bullet("duet.md", "Natural fit"))
        self.assertFalse(self.jobs["scan_growth_check"]["status"]["runtime_verified"])
        duet = (HERE / "executors" / "duet.md").read_text()
        self.assertIn("## Loop 2: cloud run", duet)
        self.assertIn("Never open Schoology or I-Tracker", duet)

    def test_loop2_chrome_chain_is_the_schoology_run_then_notes(self):
        ro = self.data["runtime_policy"]["run_order"]
        self.assertEqual(ro["order"], ["schoology_chrome_run", "biology_lesson_notes", "friday_grade_letter"])
        self.assertEqual([(x["name"], x["time"]) for x in ro["shortcuts"]],
                         [("loop2 closure", "14:35"), ("parent notes", "14:50")])
        self.assertIn("main chat", ro["shortcuts"][0]["starts"])
        self.assertIn("main chat", ro["shortcuts"][1]["starts"])
        self.assertNotIn("Opus", ro["shortcuts"][0]["model"] + ro["shortcuts"][1]["model"])
        self.assertEqual(ro["shortcuts"][0]["steps"], ["schoology_chrome_run"])
        self.assertEqual(ro["shortcuts"][1]["steps"], ["biology_lesson_notes", "friday_grade_letter"])
        for s in ro["shortcuts"]:
            self.assertIn("stays gray", s["note"])
        self.assertIn("UD Chrome on her work computer", ro["shortcut_rule"])
        self.assertIn("Unchecked", ro["shortcut_rule"])
        self.assertIn("last verified cutoff", ro["shortcut_rule"])
        self.assertIn("nothing new since", ro["shortcut_rule"])
        prompts = (HERE / "executors" / "school-claude.md").read_text().split("## Scheduled shortcuts", 1)[1].split("```text")[1:]
        self.assertEqual(len(prompts), 2)
        self.assertTrue(all("nothing new since <cutoff>" in prompt for prompt in prompts))
        steps = {r["id"]: r["step"] for r in self.tracks.plan(self.data)}
        self.assertEqual(steps["schoology_chrome_run"], 1)
        self.assertEqual(steps["intake_sweep"], 0)
        text = (HERE / "executors" / "school-claude.md").read_text()
        listed = [line.split("`")[1] for line in text.split("## Run order", 1)[1].split("\n## ", 1)[0].splitlines()
                  if line[:1].isdigit()]
        self.assertEqual(listed, ro["order"])
        bad = self.copy.deepcopy(self.data)
        bad["runtime_policy"]["run_order"]["order"].remove("biology_lesson_notes")
        self.assertTrue(any("biology_lesson_notes" in p for p in self.tracks.check_run_order(bad)))

    def test_every_loop_has_a_worker_slot(self):
        loops = self.data["runtime_policy"]["loop_workers"]["loops"]
        self.assertEqual({x["loop"]: x["state"] for x in loops}, {1: "now", 2: "now", 3: "now"})
        self.assertEqual(self.tracks.check_loop_workers(self.data), [])
        bad = self.copy.deepcopy(self.data)
        bad["runtime_policy"]["loop_workers"]["loops"][0]["how_to"] = "schedule/executors/missing.md"
        self.assertTrue(self.tracks.check_loop_workers(bad))

    def test_copilot_review_runs_from_its_github_timer(self):
        # Katherine, 2026-12-28: "Draft it as designed".
        job = next(j for j in self.data["jobs"] if j["id"] == "copilot_system_review")
        self.assertEqual(job["tracks"], {"school_claude": "none", "cloud": "none", "github": "runs"})
        self.assertEqual(self.tracks.outcome(job, False, False), ("runs", self.tracks.GITHUB_RUNS))
        workflow = (HERE.parent / ".github/workflows/weekly-system-review.yml").read_text()
        self.assertIn('cron: "17 13 * * 0"', workflow)
        self.assertIn("secrets.COPILOT_ASSIGN_TOKEN", workflow)
        bad = self.copy.deepcopy(self.data)
        next(j for j in bad["jobs"] if j["id"] == "copilot_system_review")["tracks"]["github"] = "sometimes"
        self.assertTrue(any("bad github" in p for p in self.tracks.check(bad)))

    def test_claude_duet_is_the_only_agenda_writer(self):
        # Katherine, 2026-12-30: "lets mae it be duet - duet is basically running school now.
        # keeping ai for certain categories is less mentally stressful for me".
        job = self.jobs["agenda_notes"]
        self.assertEqual(job["sole_writer"], "Claude Duet")
        self.assertEqual(job["tracks"], {"school_claude": "none", "cloud": "runs"})
        self.assertNotIn("agenda_notes", self.tracks.executor_bullet("school-claude.md", "Natural fit"))
        self.assertIn("agenda_notes", self.tracks.executor_bullet("duet.md", "Natural fit"))
        for school_on in (True, False):
            for cloud_on in (True, False):
                self.assertEqual(self.tracks.outcome(job, school_on, cloud_on),
                                 ("ask", "When you tell Claude Duet, it does it. No other AI does it."))
        import render_map
        page = render_map.job_prompt_page(self.data, job)
        self.assertIn("**Who runs it:** only Claude Duet.", page)
        self.assertNotIn("relay order (", page)
        self.assertNotIn("Loop 1 worker", page)

    def test_claude_duet_writes_the_lab_prep_cells(self):
        # Katherine, 2026-12-30: "Move to Duet" (Thursday prep's Lab / prep cells).
        prep = self.jobs["two_week_prep"]
        self.assertTrue(any(s.startswith("Write no Agenda cell.") for s in prep["startup_instructions"]))
        night = self.jobs["overnight_review"]
        self.assertEqual(night["tracks"], {"school_claude": "none", "cloud": "runs"})
        self.assertTrue(any(s.startswith("Part E, every night: the Agenda's Lab / prep cells.")
                            for s in night["startup_instructions"]))
        self.assertTrue(any("Lab / prep cells" in c for c in night["capabilities"]))
        duet = (HERE / "executors" / "duet.md").read_text(encoding="utf-8")
        self.assertIn("### Part E, every night: the Agenda's Lab / prep cells", duet)
        part_e = next(s for s in night["startup_instructions"] if s.startswith("Part E,"))
        self.assertIn("Only Claude Duet does Part E", part_e)
        self.assertIn("Only Claude Duet does Part E", duet)
        self.assertNotIn("Lab / prep cells are unchanged", json.dumps(self.data, ensure_ascii=False))

    def test_phone_page_embeds_plan_safely_and_holds_no_run_data(self):
        page = self.phone_map.page(self.data)
        blob = page.split('id="data">', 1)[1].split("</script>", 1)[0]
        self.assertNotIn("<", blob)
        self.assertEqual(len(json.loads(blob)["rows"]), 19)
        self.assertIn("Runs!A1:W'", page)
        self.assertNotIn("A2 ", blob)


if __name__ == "__main__":
    unittest.main()
