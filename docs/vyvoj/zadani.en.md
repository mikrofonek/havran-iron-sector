# HAVRAN development brief for AI

[Česky](moje-zadani.md) · English

An editorially revised and thematically consolidated summary of requirements from development. The wording has been rewritten as a clear brief for an AI assistant. This document presents the resulting specification and examples of work requests. [How I worked with AI](../DEVELOPMENT.en.md) explains the collaboration; the [player guide](../PLAYING.en.md) and [QA results](../../havran-tests-5-3/QA-5-3.md) document the released implementation.

## 1. Goal and scope

Build an original story-driven 3D shooter, HAVRAN / Iron Sector, for a desktop browser on macOS. Maintain separate Classic and Apple Silicon GPU editions, using custom game logic and WebGL rendering. The extracted game should also work offline.

Design fifteen connected missions inside the Vektor complex. Each mission needs a clear objective, an enclosed arena, its own moving boss and an identifiable exit. Preserve Viktor Rys as the protagonist and the continuity of the story involving Lea.

Acceptance criteria: both editions start using the documented instructions, the narrative connects missions and completing a mission requires its objectives to be satisfied.

## 2. Working instructions for the AI assistant

Inspect the relevant code, requirements and tests before making a change. Describe the expected outcome, implement a focused change and verify the resulting behavior. For a defect, report its cause, the fix and the retest result. Distinguish implemented features, proposals and unverified assumptions.

Use suitable development guidance from [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) and [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills), selecting instructions that fit the technology and task.

## 3. Movement, controls and interaction

Provide WASD movement, smooth mouse look in all directions, sprinting and jumping with Space. E collects a reachable item or activates a visible interactive object. Restore game controls correctly when a panel closes.

Use I for inventory, J for the journal, M for the map and Esc for settings. B toggles a forward-facing flashlight; V opens the armory. N toggles route guidance, which starts disabled. Select the knife with 0 or by scrolling through acquired weapons.

Acceptance criteria: controls match the guide, form controls take precedence over gameplay shortcuts and interactions cannot pass through an impassable wall.

## 4. Weapons, ammunition and combat

Maintain the expanded arsenal of eighteen firearms and a knife. Missions start with the knife. A defeated enemy can drop a weapon for collection with E. Weapons need appropriate ammunition capacity, reloads and collectible supplies.

Refine weapon size on screen, hand proportions and natural grips. Make recoil, firing and reloading readable. The double-barrel shotgun should fire both barrels together and perform a corresponding reload. Give the knife a clear point and a forward thrust aligned with aim.

Acceptance criteria: firing consumes the correct ammunition, reloads respect the available reserve and weapon switching does not create invalid state.

## 5. Enemies and bosses

Use appropriately scaled 3D characters with visible weapons and readable combat animations. Design perception, reaction delays, last-known-position memory, pathfinding, cover use and reload pauses.

Enemies should not track hidden player movement through walls. Keep shooting effects restrained enough to preserve scene readability. Each boss must move within the reachable space of its arena.

Acceptance criteria: characters do not pass through walls or obstacles, they use the last known position after losing sight of the player and defeating the boss enables progress toward the exit.

## 6. Story, evidence and progression

Make the story readable in the journal and briefings. Explain the protagonist's identity, mission context and current objective. Require three evidence items, inventory inspection, terminal use and defeating the boss before mission completion.

Acceptance criteria: incomplete objectives prevent mission completion, journal entries match the active chapter and a restart clears stale messages.

## 7. Levels, props and collisions

Create a readable main route with short optional branches. Limit unnecessary wandering while preserving exploration. The final campaign should contain indoor locations only.

Place furniture, plants and paintings according to each room's purpose. Keep table and chair proportions sensible and orient seating toward usable space. Leave passages and important items accessible. Resolve collisions with walls, props and characters.

Acceptance criteria: mandatory evidence and the exit remain reachable, decorations do not block the main route and the player cannot pass through solid objects.

## 8. Graphics and UI

Unify the industrial visual style and improve lighting, materials, models and scene readability. Reduce intrusive HUD elements and use appropriate weapon scale. Show weapon previews and clear prices in the armory. Make gold visually recognizable.

Provide crosshair colors including pink and yellow, a custom color picker and an immediate preview. Preserve settings after reloading the game. Use visual game references to guide original artwork and document their provenance.

## 9. Sound and music

Use appropriate firearm and reload recordings with documented provenance. Lower footsteps relative to other effects. Give each of the fifteen missions its own music motif. Provide independent, persistent music and effects volume controls.

Acceptance criteria: playback levels follow settings, changing chapters selects the correct music and audio failure does not prevent game startup.

## 10. Economy and challenges

Balance gold acquisition and weapon prices to require decisions. Prevent rewards from enabling unlimited farming through restarts. Add challenges for completing a mission with the knife or starting weapon and verify their conditions.

## 11. Performance and compatibility

Optimize both editions and verify behavior on Apple Silicon. Record baseline conditions, locate the bottleneck and repeat measurements after changes. Distinguish frame callback intervals from simulation and rendering time. Report the device, browser, resolution, scenario and measurement duration.

Acceptance criteria: optimizations preserve game rules and traversability, shared shader uniforms have compatible precision and performance claims match recorded measurements.

## 12. Testing and distribution

Prepare at least one hundred acceptance cases, one hundred regression scenarios and one hundred performance measurements. Cover gameplay, collisions, ammunition, AI, mission progression, saves and error handling. Fix findings and repeat the relevant checks. Record results, including failed or unexecuted cases and limitations.

Prepare runnable downloads for both editions, startup instructions and Czech and English documentation. Verify newly extracted distributions. Document the provenance of external assets, references and development tools.

## Example of a focused correction request

**Context:** furniture obstructs a room's main passage.

**Task for AI:** adjust prop placement and dimensions so the player can traverse the main route and reach required items. Preserve working collisions and the relationship between the furniture and the room's purpose.

**Verification:** check that evidence and the exit are reachable in both editions, and test collisions with the affected objects. Report changed files, checks performed and their results.
