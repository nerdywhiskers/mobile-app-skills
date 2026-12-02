# Starter recipes

## Expo and React Native

Use the current [create-expo-app template guide](https://docs.expo.dev/more/create-expo/) and [SDK documentation](https://docs.expo.dev/versions/latest/) to choose compatible versions. If the project pins an SDK, switch the documentation to that SDK. Record an explicit scaffold version and template, then use the generated package manager and its locked install command in CI.

Start with a routing template when the first journey needs several screens. A blank TypeScript template fits a small single-screen app. Implement the product path in the generated application rather than adding a parallel web prototype. Run the project scripts and use Expo Doctor and the dependency compatibility check when relevant. Confirm the development build path early when Expo Go lacks a required native capability. [Development builds](https://docs.expo.dev/develop/development-builds/introduction/)

For build variants, record each app ID, scheme, environment, and build command. Derive these from the existing project configuration. Validate resolved config for both development and store profiles before distributing builds. Establish an Android device install and a signed iOS device or TestFlight route for targeted platforms. Windows can use a remote iOS builder when available. [EAS Build](https://docs.expo.dev/build/introduction/)

## Unity

Use the project’s existing editor version or select a supported editor with the target platform modules installed. Keep ProjectSettings, package manifests and lock files, and source assets in Git. Keep machine-local caches, builds, and signing secrets outside Git. Set the initial scene, release app ID, and a distinct development identity where you need side-by-side installs.

Build one playable loop, for example start a level, complete it, save progress, and reopen the game. Check touch input, safe areas, and scene transitions on a target phone. Resolve the signed Android App Bundle path and, if targeting iOS, the Xcode archive and signing route. [Unity Android builds](https://docs.unity3d.com/Manual/android-BuildProcess.html) · [Unity iOS builds](https://docs.unity3d.com/Manual/iphone-BuildProcess.html)
