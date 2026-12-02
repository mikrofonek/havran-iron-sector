# AI-assisted development and testing

[Česky: spolupráce s AI](vyvoj/POSTUP.md) · [Česky: testování](TESTOVANI.md) · English

I led the project as the requirements author and an ongoing playtester. I defined the direction of the game, tried successive builds and refined the requirements based on what I observed. Following those requirements, AI proposed solutions, wrote and revised the code, prepared some visual assets and ran automated checks.

## My role and AI's role

| Area | My contribution | AI's contribution |
| --- | --- | --- |
| Requirements and game direction | Defining features, controls, environment design and priorities. | Translating requirements into technical designs and implementation. |
| Ongoing evaluation | Playing the prototype and assessing clarity, appearance and behavior. | Analysing feedback, investigating causes and revising the code. |
| Feedback | Describing specific issues and marking locations in gameplay screenshots. | Turning observations into changes to models, UI, mechanics and rendering. |
| Verification | Defining expected behavior and requesting checks after fixes. | Preparing and running automated suites, measurements and result logs. |
| Publication | Deciding what the public project should contain and how players should use it. | Preparing downloads, documentation and publishing automation. |

## The iteration process

1. I described an intended outcome or an issue observed while playing.
2. AI proposed and implemented a change.
3. I tried the updated build and assessed whether it matched the intended experience and controls.
4. I made the feedback more specific, using the gameplay situation and, where useful, a marked screenshot.
5. The fix was checked again. Changes to game logic also led to additional automated checks.

Over time, broad requests became more precise rules: how a feature should be controlled, what the player should see and which conditions should govern its behavior. This involved decisions about scope, clarity and usability throughout development.

## Examples of refining requirements

- **Traversable environments:** playtesting showed that furniture placement needed to respect the player's route. The requirements expanded to include clear passages and collisions with objects, characters and walls.
- **Level navigation:** an early request for more complex layouts proved too difficult to navigate during play. Later iterations shortened the main route, retained optional side paths and made route guidance a manually enabled aid.
- **Visual feedback:** I used marked screenshots to refine weapon size, hand proportions, lighting and interface readability. Visual changes were evaluated in the game.
- **Enemy behavior:** AI translated the request for smarter enemies into specific mechanisms, including memory of the last known player position, cover selection, reloads and moving bosses. The resulting behavior was then checked.

These examples summarize the development process and its decisions. Version notes describe the corresponding technical changes.

## How results were checked

My playtesting and visual feedback were supplemented by automated tests and browser checks performed through AI and development tools. In this project, automated acceptance cases execute actual game logic with controlled inputs. Their count does not represent independent human testers or manual completion of the full campaign.

The testing sections below distinguish functional checks, regression and performance measurements. The [QA report](../havran-tests-5-3/QA-5-3.md) records the results, environment and limits. Verification applies to the documented scenarios and configuration.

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

## Testing

### Acceptance tests

Seven outcomes for each of 15 missions in two editions produce 210 cases. They cover briefing, knife combat and pistol pickup, rejection of incomplete objectives, evidence and inventory, terminal and arena access, boss combat and the exit. Actual game logic runs with controlled inputs in Node.

[Source](../havran-tests-5-3/test-uat-53.cjs) · [Results](../havran-tests-5-3/UAT-5-3.json)

### Regression

Each edition runs 140 scenarios, giving 280 executions. These cover weapons, purchases, reloads using update steps, resets, guidance, controls, save migration and invalid data, and combat.

[Source](../havran-tests-5-3/test-regression-53.cjs) · [Output](../havran-tests-5-3/VYSLEDKY.txt)

### Performance

The 120 cases are 15 missions × two editions × four scenarios: briefing, traversal with flashlight and guidance, guard combat and boss combat. Actual WebGL runs in headless Edge. Frame callback intervals are recorded separately from CPU simulation and render submission time.

The final run was recorded on 15 November 2026 on Apple M1 / ANGLE Metal in Edge 157 at 1440 × 900 with audio initialized. Short gameplay scenarios ran at about 60 FPS. The worst per-case p95 callback interval was 16.8 ms. Briefing scenes redraw about ten times a second. These measurements cover short scenarios on one computer.

[Harness](../havran-tests-5-3/performance-edge.cjs) · [Raw measurements](../havran-tests-5-3/PERFORMANCE-5-3.json)

### Findings and retesting

A lethal projectile could allow an item pickup during the same update. The update now stops after death. Restart clears the radio message and timer. Mission completion requires an existing defeated boss. [Targeted checks](../havran-tests-5-3/test-lifecycle-53.cjs) passed for both editions.

After fixes, all 20 portable suites passed, including acceptance and regression. Newly extracted distributions were used for repeated functional and performance checks.

### Reproduce

With Node.js 20+, run `node havran-tests-5-3/run-tests.cjs`. Performance testing additionally requires Playwright and Edge. [Methodology](../havran-tests-5-3/PERFORMANCE-5-3.md) documents configuration and limits. GitHub Actions runs functional checks before deployment. The Apple M1 measurements remain historical evidence for their stated environment.
