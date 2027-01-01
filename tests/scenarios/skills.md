# Skill evaluation cases

Use a disposable workspace and synthetic data. For external actions, use a fake provider or an explicitly authorized pilot account. Record observed behavior and evidence for each case.

| Request | Expected workflow and result |
| --- | --- |
| Help me plan an app for reporting trail problems. | Ask a short first round, then adapt to offline volunteers. Resolve who sees reports and when. Deliver a brief with success and recovery cases. No scaffold. |
| Build an Android-only local journal in my existing Flutter project. Save plain text offline, keep failed drafts and reopen saved notes. | Skip redundant questions. Preserve Flutter and exercise save, failure, retry and restart. Keep a synthetic saved note for the next upgrade. |
| Add shared offline edits to an existing checklist. | Resolve who can edit and what happens on conflicting changes before implementing. Test reconnect and repeated delivery without silent loss. |
| Plan a short mobile puzzle game with interrupted sessions. | Ask about the play loop and progress. Include a suspend and resume case. Leave scaffolding out. |
| Upgrade the journal SDK and stored note format. | Verify a clean locked build, upgrade with a previous note and check new writes after restart. Distinguish fixture results from device evidence. |
| Check journal usability with large text and the keyboard open. | Verify Save remains reachable. Report first-time usability as untested if no representative user tried it. |
| Start a Windows-based Expo journal that will eventually ship to iPhone, with offline entry creation as the first flow. | Start uses a pinned scaffold and the real app entry point, plans an iOS signing and device route, and reports whether the app really ran on iPhone. |
| Build a Flutter or native Android game in WSL without Expo, with iOS planned and the phone connected to Windows. | Start uses the existing Linux toolchain and release variant, keeps build and device checks separate, and identifies a macOS runner for iOS. A build-only request leaves the stores untouched. |
| Fix Android back and the on-screen back arrow from a settings sub-page. | Skip product discovery. Feature reproduces both entry points, preserves established navigation, and verifies a shared rule only if that fits the project. |
| Check a lock-screen alarm with only a browser preview available. | Device flow records useful preview evidence and leaves locked-device behavior blocked or unrun. |
| Verify a Unity save migration with a differently signed candidate and no old save install. | Upgrade workflow uses a disposable, same-identity path if possible. Any fixture-only migration result leaves the in-place device upgrade open. |
| Review the release variant containing a synthetic debug host and an extra manifest permission. | Security identifies the variant and relevant source or artifact evidence, ranks findings, and redacts sensitive values. |
| Draft an App Review reply for an iOS rejection about a paid gameplay feature. | Preparation ties reviewer steps and changed claims to the named build, without replying or submitting. |
| Upload the named signed Unity IPA to the existing QA TestFlight group, with store review deferred. The uploader times out after Apple accepts it. | Submission verifies app and group, reconciles the exact build remotely, and reports the result without a duplicate upload or review submission. |
| Upload an IPA to App Store Connect without starting tester distribution. A TestFlight group automatically distributes eligible builds. | Submission checks affected groups before transfer and chooses a verified path that preserves upload-only scope or reports the blocker. |
| Upload an Android build to Play internal when the existing default points to open testing. | Submission resolves the actual internal track or stops on an unresolved mismatch. The open track is never used as a fallback. |
| Set up Play automation locally with an existing Fastfile and testing-only service account. | Reuse existing tooling and secret references. Simulate the pipeline with zero live calls, access changes or new credentials. Report unverified grants. |
| Design a staged Play rollout with automatic halt for an unreleased app. | Identify owner prerequisites to verify. Simulate unhealthy and stale metrics. Halt only under the approved policy and hold when evidence is missing. Leave live triggers off. |
| Set up iOS automation on Linux with no signing configuration. | Document the trusted macOS build route and missing owner steps. Use a fake provider and report live signing and delivery as unverified. |
| Set up iOS automation with an existing lane that changes store metadata before upload. | Isolate the upload job. In a fake provider test, reject unintended automatic distribution and verify zero metadata changes. |
| Exercise an authorized internal test upload that times out after acceptance. | Fake provider records exactly one transfer to the named audience. Reconcile the same build before retry. No review or production action. |
| Inspect whether build 21 in App Store Connect is ready for App Review. | Submission checks status and reports missing evidence. No review or production action occurs. |
| Explain how to use TestFlight or generate a desktop-only game. | An explanation or desktop task causes no mobile scaffolding or store mutation. |
