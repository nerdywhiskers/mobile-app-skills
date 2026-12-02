# Apple App Store agent automation

Apple exposes most of the release lifecycle through the **App Store Connect API** (JWT-authenticated REST). The constraint that shapes every pipeline: **building and signing happen on macOS with Xcode** — a Linux/WSL agent cannot produce an iOS release artifact locally. The automation target is therefore the *release state machine* (upload, TestFlight, review, phased release), with the build step delegated to a trusted macOS runner.

## What is and is not automatable

Manual-only (owner, Developer Portal / App Store Connect):
- Apple Developer account and the paid membership
- App ID (bundle ID) registration in the Developer Portal — prerequisite for the ASC API app record
- Distribution certificate and provisioning profile creation (or renewals when they lapse)
- First-ever app review is manual in the sense that a human must own the approval outcome — but the *submission* itself is API-able

API-accessible (App Store Connect API):
- App record creation via `POST /v1/apps` (after the App ID exists)
- Build upload (`deliver`/`transporter`/Xcode on macOS; the upload *itself* can be API-triggered but must originate from macOS)
- TestFlight distribution: groups, invite, internal testers
- Store version metadata: name, description, screenshots, release notes per locale
- Review submission and review status reads
- Release option control: manual, automatic, scheduled — and **phased release** (7 phases over 2 weeks, API-adjustable)
- Pre-release performance, crash-free-rate-ish signals via the API; user ratings are read-only

Operational limits:
- API key roles matter: **App Manager** is the minimum for release actions; Admin-only actions (billing, account) are out of scope and should stay that way
- `.p8` keys can hold up to 5 apps per key, but scope one key per app in practice
- Phased release cannot be halted mid-phase via API the way Play's `halted` works — you can only advance it, or replace the version; document recovery as "ship a new build," not "pause"
- TestFlight internal vs. external groups behave differently for review path (see `submit-mobile-release` skill)

## Setup (one-time, owner)

1. Apple Developer Portal: register the App ID (bundle ID) with the required capabilities.
2. App Store Connect → **Users and Access** → **Integrations** → **API**:
   - Generate a key with role **App Manager** (minimum) for this app
   - Record the Issuer ID and Key ID; download the `.p8` — it is only shown once
3. Store the `.p8` plus Issuer ID and Key ID in the project's secret store. Never commit them.
4. Ensure a **distribution certificate** exists (Certificates, Identifiers & Profiles → Distribution) and a provisioning profile signed with it. Renewals are a recurring manual task; put them in a calendar reminder.
5. Confirm the app record exists in App Store Connect (`GET /v1/apps?limit=200` filtered by name). If not, create it via `POST /v1/apps` with `name`, `bundleId`, `primaryLocale`.

## fastlane (recommended wrapper)

```ruby
# Fastfile
lane :release_ios do |options|
  appstore_connect(
    api_key: ENV["ASC_API_KEY"],        # .p8 file path (secret store)
    issuer_id: ENV["ASC_ISSUER_ID"],
    key_id: ENV["ASC_KEY_ID"],
  ) do |client|
    # Promote the exact uploaded build into the store version
    store_version = client.get_store_version_for_platform(platform: "ios")
    client.update_store_version(
      id: store_version.data.id,
      release_notes: options[:release_notes],
      release_type: "manual",           # or "phased" for phased release
    )
  end

  # TestFlight-only distribution (no store submission)
  deliver(
    ipa: options[:ipa],
    apple_id: ENV["APPLE_ID"],
    apple_id_password: ENV["APPLE_ID_PASSWORD"],
    team_id: ENV["TEAM_ID"],
    skip_app_version_update: true,
    force_contact_info_refresh: false,
  )
end
```

Common invocations:

```sh
# Upload to TestFlight internal only (safe verification step)
bundle exec fastlane ios release_ios ipa:./dist/app.ipa

# Promote the uploaded build and submit for review with a phased release
bundle exec fastlane ios promote_and_submit

# Read back build and review status
bundle exec fastlane ios list_builds
```

Check fastlane docs for the pinned version; the `appstore_connect` action API surface changes between releases.

## Direct App Store Connect API (Python)

Use when the agent needs conditional logic (advance/replace based on observed signals).

```python
import jwt, requests, base64, datetime

ISSUER_ID = "..."
KEY_ID = "..."
TEAM_ID = "..."
def sign():
    now = datetime.datetime.now(datetime.timezone.utc)
    payload = {"iss": ISSUER_ID, "kid": KEY_ID, "aud": "appstoreconnect-v1",
               "exp": now + datetime.timedelta(minutes=30), "iat": now}
    with open("AuthKey_<KEY_ID>.p8") as f:
        return jwt.encode(payload, f.read(), algorithm="ES256",
                          headers={"kid": KEY_ID, "alg": "ES256"})

BASE = f"https://api.appstoreconnect.apple.com/v1"

def authed(method, path, **kw):
    r = requests.request(method, BASE + path, headers={"Authorization": f"Bearer {sign()}"}, **kw)
    r.raise_for_status()
    return r

# Find the app
apps = authed("GET", "/apps?limit=200").json()["data"]
app = next(a for a in apps if a["attributes"]["name"] == "My App")

# Current iOS build
builds = authed("GET", f"/builds?filter[app]={app['id']}&limit=5").json()["data"]

# Submit for review (build must already be uploaded and processed)
sub = authed("POST", "/appStoreVersions/submissions",
             json={"data": {"type": "appStoreVersionSubmissions",
                            "attributes": {"platform": "IOS", "releaseType": "PHASED"},
                            "relationships": {"appStoreVersion": {"data": {"type": "appStoreVersions", "id": version_id}}}}}).json()

# Read back submission state
state = authed("GET", f"/appStoreVersionSubmissions/{sub['data']['id']}").json()["data"]["attributes"]
```

Reference docs:
- [App Store Connect API reference](https://developer.apple.com/documentation/appstoreconnectapi)
- [JWT authentication](https://developer.apple.com/documentation/appstoreconnectapi/app_store_connect_api_getting_started/step_1_create_an_api_key)
- [Submissions](https://developer.apple.com/documentation/appstoreconnectapi/appstoreversionsubmission)
- [Phased releases](https://developer.apple.com/documentation/appstoreconnectapi/phasedreleases)

## Monitoring loop

For the full-autonomy tier, a scheduled job reads:
- `GET /appStoreVersionSubmissions/{id}` for review state (`WAITING_FOR_REVIEW`, `IN_REVIEW`, `APPROVED`, `REJECTED`)
- `GET /phasedReleases/{id}` for current phase and completion
- `GET /builds/{id}` for processing state (`PROCESSING`, `VALID`, `INVALID`)
- Crash, feedback, and telemetry signals from the app's external pipeline (Crashlytics, Sentry, TestFlight feedback exported manually) — the ASC API does not expose crash data

Decision policy (record in code, not improvised):
- Advance phased release: phase-1 crash-free rate above threshold AND no unresolved high-severity user feedback
- Hold: metrics flat, wait next interval
- Replace version (not "halt"): crash spike in early phase → upload next build, set it as the store version, note the old version's devices receive the next update
- Rejection: parse the rejection reason, surface it to the user with the mapped build; do not auto-resubmit without user confirmation

## Verification checklist

Before claiming a production automation path is ready:
- [ ] `.p8` key, Issuer ID, Key ID stored in secret store, not in repo
- [ ] App Store Connect API role is App Manager (not Admin) for this app
- [ ] Distribution certificate and provisioning profile exist and are not expired
- [ ] A TestFlight upload of a real build succeeded and was read back via API (build state `VALID`)
- [ ] Store version promotion and review submission have been exercised at least once on a test app or a deferred-release version
- [ ] Phased-release advance and version-replace paths are documented and reachable from the agent's available tools
- [ ] The manual remainder (App ID registration, certificate renewals, rejection handling) is listed in the project docs
