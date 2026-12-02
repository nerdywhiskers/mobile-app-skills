# Direct upload and review

Verify provider instructions for the pinned tool version and the app's account before mutation. Where a project already has a working uploader, reuse it. Expo projects can use the official [Expo submission skill](https://github.com/expo/skills/blob/main/plugins/expo/skills/eas-app-stores/SKILL.md) or the CLI directly.

## Upload without Expo

- **Google Play:** Build and sign the AAB on the supported local host or CI runner, including Linux or WSL. Upload the signed AAB through Play Console or the Android Publisher API against the explicitly selected app and track. With an existing API pipeline, create an edit, upload the bundle, set the intended track and release status, and commit the edit only for the authorized operation. Verify the resulting version code and track. [Play release setup](https://support.google.com/googleplay/android-developer/answer/9859348) · [Bundle upload API](https://developers.google.com/android-publisher/api-ref/rest/v3/edits.bundles/upload) · [Play tracks](https://developers.google.com/android-publisher/tracks)
- **Apple:** Archive and sign on a macOS runner with Xcode, then upload with Xcode or Transporter from that runner, or use the project's existing supported Apple upload integration. On Linux or WSL, the agent can trigger the trusted macOS job once authorized and verify the returned build in App Store Connect. Record the source commit, artifact digest where available, and Apple's build ID. Apply the TestFlight distribution and review checks below. [Xcode host requirements](https://developer.apple.com/xcode/system-requirements/) · [Apple upload options](https://developer.apple.com/help/app-store-connect/manage-builds/upload-builds/)

## Google Play

- Check the existing app record, package ID, signed Android App Bundle, upload-key lineage and scoped Play credential. Confirm the actual Play track ID and the intended release status. A draft upload and a version available to testers are distinct. For first-time setup follow the current Play and Expo instructions and check account-specific closed testing eligibility. [Expo Android upload](https://docs.expo.dev/submit/android/) · [Play testing eligibility](https://support.google.com/googleplay/android-developer/answer/14151465)
- Prefer an explicit internal-testing profile for candidates when that is the requested route. Verify the exact version code and track after upload. Install via the intended test channel for device verification. Use the same version code for a requested promotion where supported. Handle review and release via Play Console or an existing authorized publisher integration. [Play tracks API](https://developers.google.com/android-publisher/tracks) · [Play publishing](https://support.google.com/googleplay/android-developer/answer/9859654)
- Check the required target SDK, applicable native compatibility, and current declarations before review. [Target API](https://developer.android.com/google/play/requirements/target-sdk) · [16 KB page sizes](https://developer.android.com/guide/practices/page-sizes)

## Apple App Store

- Check the Apple team, App Store Connect app record, bundle ID, distribution signing, scoped upload credential, and build number. Before uploading, inspect automatic distribution for all affected TestFlight groups. If the upload would distribute to a group outside the user's scope, use a verified upload path that prevents it or stop before transfer. Omitting a CLI group flag alone does not change group settings in App Store Connect. [Expo iOS upload](https://docs.expo.dev/submit/ios/) · [TestFlight internal groups](https://developer.apple.com/help/app-store-connect/test-a-beta-version/add-internal-testers)
- Track the uploaded candidate through processing. If the authorized group assignment is absent after processing, add it once when eligible. Confirm tester availability separately from assignment because export compliance or beta review can still delay installation. When the same candidate is intended for App Review later, verify it was delivered as a normal App Store Connect build. Apple's TestFlight Internal Only delivery mode limits the build to internal testing, while assigning a regular build to an internal group preserves its review path. [Apple internal testers](https://developer.apple.com/help/app-store-connect/test-a-beta-version/add-internal-testers) · [Apple build statuses](https://developer.apple.com/help/app-store-connect/reference/app-uploads/app-build-statuses)
- For a requested review submission, select the exact processed build in the intended store version. Verify metadata, review access, and the configured release option. Use App Store Connect or an existing authorized API flow. For a requested public release, verify the approved version and release action. [App Review](https://developer.apple.com/help/app-store-connect/manage-submissions-to-app-review/submit-an-app) · [Apple review API](https://developer.apple.com/documentation/appstoreconnectapi/review-submissions) · [Release options](https://developer.apple.com/help/app-store-connect/manage-your-apps-availability/select-an-app-store-version-release-option)
- Check current Apple SDK and privacy-manifest requirements. [Apple submission requirements](https://developer.apple.com/support/upcoming-requirements/) · [Apple privacy manifests](https://developer.apple.com/documentation/bundleresources/privacy-manifest-files)

## EAS examples

These PowerShell examples assume pinned EAS CLI, app credentials configured, and a project profile whose resolved settings match the authorized destination. Use exactly one build selector. The first two commands are alternative Android examples. The last two are alternative iOS examples. Include `--groups` only when the named internal group assignment is authorized. Verify any automatic TestFlight distribution before an upload-only operation.

```powershell
eas submit --platform android --profile play-internal --id $androidBuildId --non-interactive --wait
eas submit --platform android --profile play-internal --path ./artifacts/app.aab --non-interactive --wait
eas submit --platform ios --profile testflight-internal --id $iosBuildId --non-interactive --wait
eas submit --platform ios --profile testflight-internal --path ./artifacts/app.ipa --groups $testFlightGroup --non-interactive --wait
```

Unity and other engines can hand over a correctly signed `.aab` or `.ipa`. Preserve the project's original artifact and signing process. EAS needs its own project and submit configuration when used as uploader. The team's existing Play Console/API or App Store Connect/Transporter workflow is also valid. [EAS CLI options](https://docs.expo.dev/eas/cli/#eas-submit) · [Non-Expo artifacts](https://docs.expo.dev/deploy/submit-to-app-stores#can-i-submit-builds-that-were-not-built-with-expo-build)

## Failure and rollout

After an uncertain upload, check the existing submission and remote app by app identity and version before retrying. Stop on wrong identity, unexpected destination, an approved build mismatch, or unresolved authorization. If a binary is rejected, preserve the receipt before replacing it and use a fresh build number where required. For eligible update rollouts, document the meaning of pause or halt, and the forward fix for devices that already received the update. [Play staged rollout](https://support.google.com/googleplay/android-developer/answer/6346149) · [Apple phased updates](https://developer.apple.com/help/app-store-connect/update-your-app/release-a-version-update-in-phases/)
