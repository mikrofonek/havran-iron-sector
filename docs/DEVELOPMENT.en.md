# Development and testing

[Česky](TESTOVANI.md) · English

HAVRAN was developed iteratively with AI-assisted implementation and repeated verification of game behavior. Public documentation covers the technical design, version changes, automated checks and their results.

## Version changes

| Version | Technical changes | Verification |
| --- | --- | --- |
| Prototype | WebGL renderer and controls. | Shader compilation and browser startup. |
| 4.8 | Save validation, progress transfer and audio failure handling. | Corrupt saves, startup, interaction visibility, FOV projection and import/export. |
| 5.0 | Eighteen firearms, knife starts, dropped weapons, collisions and inventory. | All 15 missions' objectives, ammunition, reloads, collisions and one-time rewards. |
| 5.1 | Models, crosshair settings and guard tactics. | Saved preferences, AI routes and memory, reloads and graphics state. |
| 5.2 | Shorter room sequences, optional guidance and projectile effects. | Thirteen suites covering access, objectives, N toggling, projectiles, sound and existing behavior. |
| 5.3 | Moving bosses, indoor communications mission and expanded verification. | 210 acceptance cases, 140 regression scenarios per edition and 120 short performance cases. |

Historical release notes and retained logs are in `docs/vyvoj/`. The [player guide](PLAYING.en.md) describes the current version.

## Acceptance tests

Seven outcomes for each of 15 missions in two editions produce 210 cases. They cover briefing, knife combat and pistol pickup, rejection of incomplete objectives, evidence and inventory, terminal and arena access, boss combat and the exit. Actual game logic runs with controlled inputs in Node.

[Source](../havran-tests-5-3/test-uat-53.cjs) · [Results](../havran-tests-5-3/UAT-5-3.json)

## Regression

Each edition runs 140 scenarios, giving 280 executions. These cover weapons, purchases, reloads using update steps, resets, guidance, controls, save migration and invalid data, and combat.

[Source](../havran-tests-5-3/test-regression-53.cjs) · [Output](../havran-tests-5-3/VYSLEDKY.txt)

## Performance

The 120 cases are 15 missions × two editions × four scenarios: briefing, traversal with flashlight and guidance, guard combat and boss combat. Actual WebGL runs in headless Edge. Frame callback intervals are recorded separately from CPU simulation and render submission time.

The final run was recorded on 15 November 2026 on Apple M1 / ANGLE Metal in Edge 157 at 1440 × 900 with audio initialized. Short gameplay scenarios ran at about 60 FPS. The worst per-case p95 callback interval was 16.8 ms. Briefing scenes redraw about ten times a second. These measurements cover short scenarios on one computer.

[Harness](../havran-tests-5-3/performance-edge.cjs) · [Raw measurements](../havran-tests-5-3/PERFORMANCE-5-3.json)

## Findings and retesting

A lethal projectile could allow an item pickup during the same update. The update now stops after death. Restart clears the radio message and timer. Mission completion requires an existing defeated boss. [Targeted checks](../havran-tests-5-3/test-lifecycle-53.cjs) passed for both editions.

After fixes, all 20 portable suites passed, including acceptance and regression. Newly extracted distributions were used for repeated functional and performance checks.

## Reproduce

With Node.js 20+, run `node havran-tests-5-3/run-tests.cjs`. Performance testing additionally requires Playwright and Edge. [Methodology](../havran-tests-5-3/PERFORMANCE-5-3.md) documents configuration and limits. GitHub Actions runs functional checks before deployment. The Apple M1 measurements remain historical evidence for their stated environment.
