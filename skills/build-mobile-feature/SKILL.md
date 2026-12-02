---
name: build-mobile-feature
description: Implement or repair a feature in an existing mobile app or game, including targeted refactoring of the affected flow. Use for requested code changes to screens, gameplay, navigation, persistence, or platform integrations.
---

# Build a mobile feature

1. Trace the real entry points, state ownership, persistence, shared UI or input primitives, and any native integration. Confirm the expected user-visible behavior. For a fix, reproduce the failure through the closest available end-user path and retain evidence before editing.
2. Keep the change in the affected feature. Reuse the project's components and conventions. Keep state near its owners, share the same decision where different entry points promise the same behavior, and introduce a platform boundary when it simplifies genuinely different implementations. Move logic out of a crowded root only as needed to preserve clear ownership.
3. Model the states that matter for the change, such as loading, denial, cancellation, retry, concurrent taps, and navigation away. Preserve previous data formats and callers where the feature contract requires them. If the change spans a durable migration or background process, include interruption and restart in its acceptance criteria.
4. Add a focused test when existing tests miss a regression. Run existing checks and the user's journey. Use the strongest available surface for the claim. For example, a native permission, GPU effect, or background transition requires suitable native evidence. Use a representative fixture for performance work and measure before and after.
5. Report changed behavior, verified paths, and meaningful evidence gaps. Record deferred debt only when it affects future work, with a concrete trigger such as repeated edits to the same shared root or a second platform implementation.
