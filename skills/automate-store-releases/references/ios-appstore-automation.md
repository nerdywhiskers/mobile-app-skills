# Apple App Store agent automation

For setup alone, use local fixtures and a fake provider. Leave credentials, provider state and live triggers untouched. Check the pinned uploader and current provider documentation before enabling a live job.

## Apple setup and job boundaries

- Inventory the bundle ID, team, App Store Connect app ID, signing certificate, provisioning profile and trusted macOS build route. Confirm owner steps for missing resources and renewal. Reuse existing credentials with sufficient scope. Keep private keys in the secret store.
- Inspect existing fastlane lanes, including hooks. An upload job must take the specified signed IPA and avoid store version edits, metadata changes, review submission and release. Check automatic TestFlight groups before transfer. If upload alone cannot preserve the requested audience, stop.
- For authorized tester distribution, match the exact processed build, platform, version and group IDs. Verify actual availability separately from processing. A review job must resolve the requested store version and selected build before submission.
- For authorized phased releases, read the current phase and available controls. Check health against policy before any change. On rejection, report the affected build and reason. Replacement builds or resubmission require coverage in the authorized workflow.

## Fixture test

Configure a fake app with one automatic group that includes external testers. Request an upload with no distribution. Expect zero transfers when the group cannot be excluded. Then simulate a permitted upload accepted before timeout. Expect one transfer, a lookup by app and build, and zero store version edits.

Reference docs:
- [App Store Connect API reference](https://developer.apple.com/documentation/appstoreconnectapi)
- [JWT authentication](https://developer.apple.com/documentation/appstoreconnectapi/app_store_connect_api_getting_started/step_1_create_an_api_key)
- [Submissions](https://developer.apple.com/documentation/appstoreconnectapi/appstoreversionsubmission)
- [Phased releases](https://developer.apple.com/documentation/appstoreconnectapi/phasedreleases)
