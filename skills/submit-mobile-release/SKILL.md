---
name: submit-mobile-release
description: Upload a signed mobile build, distribute it to an authorized test channel, submit it for store review, or manage a requested release on Google Play or Apple App Store Connect. Use for a named store action and its verification.
---

# Submit a mobile release

1. Resolve the requested operation, platform, store app and account, destination, and exact candidate. Distinguish upload, tester distribution, review submission, public release, and OTA. A build-only, status-only, planning, or documentation request leaves store state unchanged. An explicit request authorizes its resolved operation. If trusted configuration and context cannot resolve a material ambiguity, clarify it before mutation.
2. Preflight the signed artifact or immutable build ID, package or bundle ID, version and build number, signing and provenance, and destination profile. Resolve Apple team, App Store Connect app ID and test group, or Google package and Play track as applicable. Use [store upload and review](references/store-upload.md) for direct commands and manual alternatives. For a build from outside Expo, verify the signed local artifact before using its path.
3. Check remote state for an existing submission and use the project's trusted CI or uploader where available. Print a redacted summary of the exact action and run only that action. Use explicitly named profiles and exact builds. Keep store credentials in the project's secret store and keep privileged jobs away from untrusted code.
4. Record the submission ID and verify provider state for the same artifact. If upload times out, use the submission ID when available and look up the exact store account, app, platform, version, and build number. Check again while the result could still be processing. Retry only when provider evidence establishes that the original upload failed or was never accepted. A single empty result is inconclusive. If processing continues beyond the available wait, record the last observed state and what to check next.
5. Return a receipt with source commit, build ID or digest, app ID, version/build number, action, destination, available uploader and store IDs, and observed status. Distinguish upload, test availability, store-installed smoke test, review, approval, and public availability. Mark unavailable IDs and include remaining checks and the recovery path.

For OTA, resolve a compatible installed runtime and explicit update channel, use the matching release config and scan the exported payload. Publish only if requested, then observe receipt on a compatible build. Native changes need the binary workflow. [Expo runtime versions](https://docs.expo.dev/eas-update/runtime-versions/)
