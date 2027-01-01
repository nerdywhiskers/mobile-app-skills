# Google Play agent automation

For setup alone, use local fixtures and a fake provider. Leave credentials, provider state and live triggers untouched. Check the pinned uploader and current provider documentation before enabling a live job.

## Play setup and job boundaries

- Inventory the package, signing identity, existing Play Console record, enabled Android Publisher API, service identity and app-specific grants. Confirm outstanding account, first-release and track eligibility steps with the owner. Keep credentials in the secret store.
- Inspect fastlane supply configuration and hooks. Bind the exact signed AAB and package to an explicit track and release status. Disable unrelated listing changes. Treat provider validation as remote activity. A validation result cannot prove a committed draft or tester availability.
- For an authorized edit, inspect existing track state, preserve unrelated releases and verify the expected version code before commit. Read back the committed track and status. For promotion or halt, target the existing release without rebuilding or uploading another bundle.
- For staged rollout, enforce the approved fraction, observation window and health thresholds. Check actual state after each change. Document recovery for users who already installed the affected build.

## Fixture test

Set the fake uploader default to production and authorize only internal testing. Assert that only the internal track receives the named version. Remove the track mapping and expect zero writes. Simulate a timeout after commit and verify a lookup before any retry.

Reference docs:
- [API reference](https://developers.google.com/android-publisher/api-ref/rest/v3)
- [Bundle upload](https://developers.google.com/android-publisher/api-ref/rest/v3/edits.bundles/upload)
- [Tracks](https://developers.google.com/android-publisher/api-ref/rest/v3/tracks)
- [Release setup guide](https://support.google.com/googleplay/android-developer/answer/9859348)
