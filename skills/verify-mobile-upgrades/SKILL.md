---
name: verify-mobile-upgrades
description: Verify that a mobile app or game preserves user state through an upgrade, migration, restore, interrupted download, or background retry. Use when a fresh install would miss the affected behavior.
---

# Verify mobile upgrades and recovery

1. Identify the source versions and affected schemas, files, save slots, keys, or background tasks. Choose a prior version with representative synthetic data. Record its app identity, signing lineage, version, and installation source. Capture the expected old state before making changes. Reuse the project’s saved synthetic example and acceptance cases when available. Check the promised behavior after upgrading, including offline access or resumed progress where relevant.
2. Upgrade in place with the same identity and compatible signing. Prefer a disposable test installation with known fixtures. Preserve the previous install for the migration check. If only a differently signed or fresh candidate is available, run lower-level migration checks and leave the device upgrade case open.
3. Verify the old data is usable, new writes persist, and a force-quit followed by relaunch shows the same state. Exercise repeated startup. Check the relevant interruptions at operation boundaries, such as process termination, cancellation, a dropped connection, a full disk, or a concurrent retry. For a large asset or model, use representative size and timings when feasible.
4. Validate recovery with a representative fixture. Check which artifacts are app-owned before cleanup. For a schema change that cannot be reversed, verify an appropriate supported restore or forward fix and record the remaining recovery limits. Keep real personal data out of the fixture and logs.

Report prior and candidate versions, same-identity evidence, before-and-after invariants, interruption and recovery results, any timings, and remaining device checks. Label a fresh install, simulated migration, and in-place device upgrade separately.
