# Build on Linux or WSL without Expo

Use the project's own build system. Find the build entry point, pinned toolchain, variants, and signing configuration before choosing commands. For an existing app, reproduce its current build in a clean checkout before changing the pipeline.

## Android

Set up the JDK required by the project's Android Gradle Plugin, the Android SDK platform and build tools it targets, and the NDK/CMake versions if the project requires them. Install the Linux versions when building in WSL. Use the project’s Gradle wrapper and locked dependencies. Keep developer SDK paths and release signing material outside version control. CI should receive the correct upload key through its trusted secret store.

| Project | Local device build | Store artifact |
| --- | --- | --- |
| Native Android or React Native with a native Android project | From the Gradle root, typically `./gradlew :app:assembleDebug` | Typically `./gradlew :app:bundleRelease` after configuring release signing |
| Flutter | `flutter build apk --debug` | `flutter build appbundle --release` after configuring release signing |
| Unity or Godot | Use the installed editor, Android export modules, and project’s test export profile | Export a signed Android App Bundle using the project’s release profile. Check that the pinned editor and export tools support the selected Linux host. |

The Gradle module and tasks depend on the repo. A React Native project may use `android/` as its Gradle root, and flavors can change task names. Use the resolved variant to locate the output and verify its application ID, version code, signing, and digest. Use an APK for a direct device install, or install the store candidate through the Play test track. [Android command-line builds](https://developer.android.com/build/building-cmdline) · [React Native Android signing](https://reactnative.dev/docs/signed-apk-android) · [Flutter Android releases](https://docs.flutter.dev/deployment/android) · [Unity Android builds](https://docs.unity3d.com/Manual/android-BuildProcess.html) · [Godot Android export](https://docs.godotengine.org/en/stable/tutorials/export/exporting_for_android.html)

## WSL-specific setup

- Keep the checkout and build caches on the WSL filesystem, such as `~/src/my-app`, when using Linux tools. If the Windows working copy has local edits, preserve them and verify the selected commit or working copy before building elsewhere. Keep wrapper shell scripts LF and executable in Git. Keep generated files and caches separate between Windows and WSL.
- Choose one device connection route. You can build in WSL and use Windows Android platform-tools with an APK copied to a Windows-accessible path. For Linux ADB inside WSL 2, attach the phone through USB/IP or use supported Android wireless debugging. Confirm it appears in `adb devices` before testing. A successful build does not depend on an attached device.
- For CI, use the same project entry point on a clean Linux runner. Record the distro or runner image, JDK, SDK/NDK versions, exact build variant, commit, and artifact digest. Report an unavailable device install separately from build success.

[WSL filesystem guidance](https://learn.microsoft.com/en-us/windows/wsl/filesystems) · [WSL USB devices](https://learn.microsoft.com/en-us/windows/wsl/connect-usb) · [Android Debug Bridge](https://developer.android.com/tools/adb)

## iOS from a Linux or Windows workstation

Develop and run portable checks locally. Send the exact source commit to a macOS machine or CI runner with a compatible Xcode installation for the native iOS archive, signing, and export. For Flutter this can run `flutter build ipa` on the Mac. For Xcode-based apps and game exports, use the project’s scheme and archive/export workflow on the Mac. Keep Apple signing assets in the runner's trusted credential store. Bring back the signed artifact and its provenance or use the same runner for authorized upload through Xcode or Transporter.

A Linux or WSL-only run leaves native iOS build success and iPhone testing open until there is evidence from the Mac build and the device. [Xcode host requirements](https://developer.apple.com/xcode/system-requirements/) · [Flutter iOS releases](https://docs.flutter.dev/deployment/ios) · [Apple upload options](https://developer.apple.com/help/app-store-connect/manage-builds/upload-builds/)
