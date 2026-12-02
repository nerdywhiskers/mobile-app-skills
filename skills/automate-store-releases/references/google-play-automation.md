# Google Play agent automation

Google Play exposes the full release lifecycle through the **Google Play Android Developer API (androidpublisher v3)**. All writes happen inside an edit session: `edits.insert` → mutations → `edits.commit`. Fastlane `supply` wraps this API and is the default choice unless conditional release logic is needed.

## What is and is not automatable

Manual-only (account owner, Play Console):
- Creating the app record and the developer account itself
- Enabling a testing track's first time / eligibility setup
- Granting a service account access to a specific app
- The first production rollout of a brand-new app (the API accepts only draft releases until the app has shipped once through Play Console)

API-accessible:
- Upload AAB/APK to any track (internal, alpha, beta, production, custom)
- Release status: `draft`, `inProgress` (staged rollout), `completed` (full), `halted` (rollback)
- Staged rollout fraction and promotion between tracks
- Metadata: title, descriptions, screenshots, release notes per language, icons
- Read review status, staged rollout state, listing data

Operational limits:
- One in-flight upload per service account across all apps — queue, do not parallelize
- Service account access is per-app; it does not inherit owner permissions
- Release notes cap at 500 characters per language (Apple allows 4000)
- Google review queue can be polled, not skipped; policy suspensions are not recoverable via API

## Setup (one-time, owner)

1. GCP project → enable **Google Play Android Developer API**.
2. Create a service account; download the JSON key. Store it in the project's secret store. Never commit it.
3. Play Console → **Users and Permissions** → invite the service account email → grant the least needed scope:
   - `View app information` (read)
   - `Manage testing track releases` (alpha/beta/internal only)
   - `Manage production releases` (production)
4. Confirm the app already exists in Play Console and has shipped at least once to production if production automation is the goal.

## fastlane supply

```ruby
# Fastfile
lane :release do |options|
  gradle(task: "bundleRelease")
  supply(
    track: options[:track],            # internal, beta, production, or custom track name
    aab: "./app/build/outputs/bundle/release/app-release.aab",
    release_status: options[:status],   # draft, inProgress, completed, halted
    rollout: options[:rollout],         # fraction 0.0-1.0, only for inProgress
    skip_upload_metadata: true,
    skip_upload_images: true,
    skip_upload_screenshots: true,
    skip_upload_changelogs: true,
    validate_only: options[:dry_run] || false
  )
end
```

Common invocations:

```sh
# Draft upload to internal (safe verification step)
bundle exec fastlane android release track:internal status:draft dry_run:true
bundle exec fastlane android release track:internal status:draft

# Staged rollout to production at 10%
bundle exec fastlane android release track:production status:inProgress rollout:0.10

# Full release of an in-progress rollout
bundle exec fastlane android release track:production status:completed

# Halt (rollback) a staged rollout
bundle exec fastlane android release track:production status:halted
```

Check `fastlane` documentation for the pinned version in use; option names are stable but flags change between major versions.

## Direct Android Publisher API (Python)

Use when the agent needs conditional logic (promote/halt based on observed signals).

```python
from google.oauth2 import service_account
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/androidpublisher"]

def client(key_path, package):
    creds = service_account.Credentials.from_service_account_file(key_path, scopes=SCOPES)
    svc = build("androidpublisher", "v3", credentials=creds)
    return svc.edit(packageName=package)

def upload_and_rollout(key_path, package, aab_path, track, fraction, release_notes):
    edit = client(key_path, package).insert().execute()
    edit_id = edit["id"]
    api = client(key_path, package)  # re-bind for subsequent calls
    # Upload bundle (requires base64 of the AAB; see uploads.uploadAll)
    # Then set track:
    api.tracks().patch(
        track=track,
        editId=edit_id,
        body={
            "releases": [{
                "name": release_notes,
                "status": "inProgress" if fraction < 1.0 else "completed",
                "userFraction": fraction,
                # "versionCodes": ["12345"],  # set after upload returns the code
            }]
        },
    ).execute()
    api.commit(editId=edit_id).execute()
```

Reference docs:
- [API reference](https://developers.google.com/android-publisher/api-ref/rest/v3)
- [Bundle upload](https://developers.google.com/android-publisher/api-ref/rest/v3/edits.bundles/upload)
- [Tracks](https://developers.google.com/android-publisher/api-ref/rest/v3/tracks)
- [Release setup guide](https://support.google.com/googleplay/android-developer/answer/9859348)

## Monitoring loop

For the full-autonomy tier, a scheduled job reads:
- `edits.tracks.get` for the current rollout fraction and release status
- `edits.details.get` for listing state
- Crash and review signals via the separate Play Developer API endpoints or Play Console export

Decision policy (record in code, not improvised):
- Promote: crash rate below threshold AND no unresolved high-severity reviews
- Hold: metrics flat, wait next interval
- Halt: crash rate above threshold OR user feedback spike → set `status: halted` and alert

## Verification checklist

Before claiming a production automation path is ready:
- [ ] Service account key stored in secret store, not in repo
- [ ] Play Console shows the service account with the intended scope for this app
- [ ] `supply validate_only` or a draft internal upload succeeded and was read back via API
- [ ] Rollout and halt paths have been exercised at least once on a testing track
- [ ] The halt/recovery path is documented and reachable from the agent's available tools
- [ ] The manual remainder (app creation, first production release, per-app grant) is listed in the project docs
