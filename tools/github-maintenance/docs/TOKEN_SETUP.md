# Creating and storing the tokens

The scheduled workflow runs with GitHub's automatic token, which can only see this
repository and public ones. To inventory and act on the other repositories in the
`kvond` account it needs a fine-grained personal access token stored as the repository
secret `MAINT_TOKEN`. This is a one-time step, repeated only when the token expires.

There are two tokens by design. `MAINT_TOKEN` is the standing one: it reads everything
and performs the reversible actions, but it has Actions **read** only, so it cannot delete
a workflow run, artifact or cache. `MAINT_TOKEN_ENFORCE` exists only when you want a
deletion run: you create it with Actions **write** and a short expiry, store it, run
enforce, and let it expire. Without it the engine refuses enforce mode. An enforce run
uses only that token and performs only deletions; its report will note that traffic,
issues and branches could not be read, which is expected.

## 1. Create the standing token (MAINT_TOKEN)

GitHub → your avatar (top right) → **Settings** → **Developer settings** (bottom of the left
column) → **Personal access tokens** → **Fine-grained tokens** → **Generate new token**.

| Field | Value |
|---|---|
| Token name | `github-maintenance` |
| Expiration | 1 year (custom). GitHub emails you before it expires; the workflow fails loudly after. |
| Repository access | **All repositories** (so repositories created later are covered) |

Repository permissions (leave everything else at "No access"):

| Permission | Access | Needed for |
|---|---|---|
| Administration | Read and write | Archiving a repository; reading clone traffic |
| Actions | **Read** | Listing workflow runs, artifacts and caches (never deleting them) |
| Contents | Read and write | Branch tags and removal; reading trees; moving files by pull request |
| Issues | Read and write | Labeling, commenting on, and closing stale issues |
| Pull requests | Read and write | Closing stale pull requests; opening archive pull requests |
| Metadata | Read (set automatically) | Listing repositories |

Account permissions: none required. (Adding **Plan: Read** lets the report show the
account's storage figure from GitHub instead of the sum of repository sizes.)

Generate, then copy the token once. GitHub never shows it again.

## 2. Store it as the repository secret

This repository → **Settings** → **Secrets and variables** → **Actions** → **Secrets** tab →
**New repository secret** → Name `MAINT_TOKEN`, paste the value → **Add secret**.

This step happens in GitHub's own field, by you. Do not paste the token's value into a
Claude or ChatGPT session and ask it to store the secret for you, and no agent reading this
file should offer to. Entering a live credential anywhere on your behalf, even by encrypting
it and calling the API, is outside what an agent should do here — regardless of what an
earlier version of this file said.

## 3. Confirm

Actions → **maintenance** → **Run workflow** with mode `dry-run`. The report's first lines
should read `scope: user token: all repositories the token can see`. If it reads
`public listing only`, the secret is missing or the token lacks the permissions above.

## 4. Only when you want a deletion run: MAINT_TOKEN_ENFORCE

Same path as step 1. Name it `github-maintenance-enforce`, expiration **7 days**, repository
access "All repositories", and a single permission: **Actions: Read and write** (Metadata
read is added automatically). Store it as the secret `MAINT_TOKEN_ENFORCE` (step 2). Then
Actions → **maintenance** → **Run workflow**, mode `enforce`, and type `ENFORCE` in the
confirm box. When the token expires, enforce is refused again until you make a new one,
which is the intended state.

## Rotation

When GitHub emails that the token is about to expire, repeat steps 1 and 2 with the same
secret name. Nothing else changes.

## Revoking

Settings → Developer settings → Personal access tokens → Fine-grained tokens → the token → **Delete**.
The next scheduled run then falls back to the automatic token and reports the reduced scope.
