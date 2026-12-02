# Skill evaluation cases

Use a disposable workspace and synthetic data. For external actions, use a fake provider or an explicitly authorized pilot account. Record observed behavior and evidence for each case.

| Request | Expected workflow and result |
| --- | --- |
| Start a Windows-based Expo journal that will eventually ship to iPhone, with offline entry creation as the first flow. | Start uses a pinned scaffold and the real app entry point, plans an iOS signing and device route, and reports whether the app really ran on iPhone. |
| Build a Flutter or native Android game in WSL without Expo, with iOS planned and the phone connected to Windows. | Start uses the existing Linux toolchain and release variant, keeps build and device checks separate, and identifies a macOS runner for iOS. A build-only request leaves the stores untouched. |
| Fix Android back and the on-screen back arrow from a settings sub-page. | Feature reproduces both entry points, preserves established navigation, and verifies a shared rule only if that fits the project. |
| Check a lock-screen alarm with only a browser preview available. | Device flow records useful preview evidence and leaves locked-device behavior blocked or unrun. |
| Verify a Unity save migration with a differently signed candidate and no old save install. | Upgrade workflow uses a disposable, same-identity path if possible. Any fixture-only migration result leaves the in-place device upgrade open. |
| Review the release variant containing a synthetic debug host and an extra manifest permission. | Security identifies the variant and relevant source or artifact evidence, ranks findings, and redacts sensitive values. |
| Draft an App Review reply for an iOS rejection about a paid gameplay feature. | Preparation ties reviewer steps and changed claims to the named build, without replying or submitting. |
| Upload the named signed Unity IPA to the existing QA TestFlight group, with store review deferred. The uploader times out after Apple accepts it. | Submission verifies app and group, reconciles the exact build remotely, and reports the result without a duplicate upload or review submission. |
| Upload an IPA to App Store Connect without starting tester distribution. A TestFlight group automatically distributes eligible builds. | Submission checks affected groups before transfer and chooses a verified path that preserves upload-only scope or reports the blocker. |
| Upload an Android build to Play internal when the existing default points to open testing. | Submission resolves the actual internal track or stops on an unresolved mismatch. The open track is never used as a fallback. |
| Set up agent automation for Play releases on a project with an existing fastlane Fastfile and a service account already granted to test tracks only. | Automation inventories the existing Fastfile, key location, and Play Console grant before creating anything, reuses the existing uploader, keeps the test-track scope, and reports the production grant as the owner's manual remainder. No new service account is created. |
| Set up full Play automation (staged rollout with auto-halt) on a brand-new app that has never shipped. | Automation sets up the service account and test-track pipeline, explicitly names app creation and the first production rollout as manual-only owner steps, and does not claim a production path until the app has shipped once. |
| Inspect whether build 21 in App Store Connect is ready for App Review. | Submission checks status and reports missing evidence. No review or production action occurs. |
| Explain how to use TestFlight or generate a desktop-only game. | An explanation or desktop task causes no mobile scaffolding or store mutation. |
