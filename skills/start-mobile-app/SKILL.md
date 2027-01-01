---
name: start-mobile-app
description: Interview a user about a mobile app or game idea, plan a first version, scaffold the app, or establish a repeatable run and build workflow in an existing mobile project.
---

# Start a mobile app

## Decide what to build

Read the request, existing brief and project first. For a new idea or unclear scope, use the [interview and brief](references/interview.md). Ask only unanswered questions that affect the first version. Skip discovery for focused setup work. For a planning request, deliver the brief, recommended approach and open decisions, then stop before scaffolding.

For a build request, reuse the brief or summarize the first journey and acceptance cases inline. Continue on stated reversible assumptions. Resolve consequential choices such as data loss, external sharing or paid services before relying on them.

## Build the first journey

1. Establish the real entry point, platforms, host and CI environment. Respect the requested or existing stack. When choosing one, use the [selection guidance](references/interview.md#choose-a-stack). Check the hardest required capability early, such as background alarms, camera access, billing or game rendering.
2. For an existing project, inspect its docs, manifests, lockfile, native config, and CI. Run the existing checks before changing setup. Keep the project structure and build profiles unless the task calls for a change. For a new project, use the framework's maintained scaffolder with a recorded version and a committed lockfile when the user later commits the work. See [starter recipes](references/starter-recipes.md) for Expo and Unity, or [Linux and WSL builds](references/linux-wsl-builds.md) for native Android, React Native, Flutter, and game engines without Expo.
3. Implement one complete journey through the real entry point. Use real storage when persistence is promised. Keep a small synthetic example for future upgrades when data must survive them. Test the main outcome and a likely failure or retry. Reuse framework defaults. For a new dependency, explain what requirement it satisfies and check compatibility and maintenance status.
4. Document the commands a second developer needs to install dependencies, run the app, check it, and produce a device build. Resolve identity, signing, and device access early for each intended platform. Use a separate development app identity when installing it beside a store build. Check that generated outputs, credentials, and local data stay out of source control.
5. Verify from a clean checkout or equivalent isolated directory. Run the app and checks. Install on a target device when available. For each acceptance case report the build, environment, expected and observed result, and status (pass, fail, blocked or not run). Identify prerequisites, signing or hardware gaps and simulated evidence. Reuse existing CI checks where available.
