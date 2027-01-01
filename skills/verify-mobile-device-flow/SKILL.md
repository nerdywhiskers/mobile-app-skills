---
name: verify-mobile-device-flow
description: Verify a mobile app or game journey on an emulator, phone, tablet, or store-installed build. Use for device QA, native behavior, visual and accessibility regressions, or release-candidate smoke tests.
---

# Verify a mobile device flow

1. Record the exact build, installation source, device or emulator, OS, and starting state. Use a disposable identity or synthetic test profile for repeatable cases. Check what an existing installation contains before changing it.
2. Write the shortest observable user journey that reaches the changed behavior. Reuse the acceptance cases from the brief or issue when available. Include one high-value failure or recovery case. Match the test surface to the claim. Use a browser for fast visual feedback, an emulator for supported OS behavior, and a physical device for hardware or environmental dependencies. Test store delivery with an installation from the intended store channel.
3. Exercise applicable OS transitions such as awaiting a permission prompt, denial and grant from Settings, lock or background, foreground, force-quit and relaunch, rotation, and network loss. For games, consider first play, touch and audio interruptions, save/resume, and frame pacing on a representative lower-end device. For UI changes, check safe areas, readable text, input focus, and relevant accessibility settings. Check whether large text, a keyboard or screen reader navigation prevents completion. Compare related screens for consistent controls and feedback. For a pilot, observe a representative first-time user attempting the main task without coaching when possible. Record sticking points or mark that usability check as not run.
4. Collect redacted screenshots, video, logs, or timings only where they establish a result. Record what happened and compare it to the expected outcome. If blocked, run independent checks and document the device, build, permission, or elapsed time still needed.

Report each case with build, environment, fixture, user steps, expected and observed behavior, evidence, and status. Use `pass`, `fail`, `blocked`, or `not run`. Distinguish source inspection, simulation, emulator, physical device, and store install.
