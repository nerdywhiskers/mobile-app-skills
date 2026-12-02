---
name: start-mobile-app
description: Scaffold a new mobile app or game, or establish the first repeatable run and build workflow in an existing mobile project. Use for project setup and a first working user journey.
---

# Start a mobile app

1. Establish the real product entry point, target platforms, framework, host and CI environment, and first user journey. Use the user's stack when specified. Identify the capability most likely to require a native build, such as background alarms, camera access, billing, or game rendering.
2. For an existing project, inspect its docs, manifests, lockfile, native config, and CI. Run the existing checks before changing setup. Keep the project structure and build profiles unless the task calls for a change. For a new project, use the framework's maintained scaffolder with a recorded version and a committed lockfile when the user later commits the work. See [starter recipes](references/starter-recipes.md) for Expo and Unity, or [Linux and WSL builds](references/linux-wsl-builds.md) for native Android, React Native, Flutter, and game engines without Expo.
3. Wire one complete journey through the real app entry point. Use synthetic data where a backend is unnecessary. Add a focused check for the first important behavior. Reuse framework defaults and introduce dependencies only when the journey needs them.
4. Document the commands a second developer needs to install dependencies, run the app, check it, and produce a device build. Resolve identity, signing, and device access early for each intended platform. Use a separate development app identity when installing it beside a store build. Check that generated outputs, credentials, and local data stay out of source control.
5. Verify the setup from a clean checkout or equivalent isolated directory. Run the app and checks. Install on a target device when available. Report prerequisites, the first working journey, build identity, checks observed, and any signing or hardware blocker. Label a simulator or browser run accurately.
