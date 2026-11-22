# Partner takeover and opt-in Debug Mode

When the leader dies and a living follower is available, the survivor takes control at their existing position. The normal role-exchange routine preserves their character identity, movement, animation, solid-object attachment and underwater air. The dead actor's follower record is removed completely, preventing the recovery AI from recreating them. The configured pair and its graphics banks remain intact; normal next-level/restart initialization restores both characters.

A follower killed directly by enemy/pit damage or drowning is also removed for the remainder of the level. A recovery-flight follower can become the leader in place, with AI control released and ordinary airborne physics restored. An unspawned follower waiting to recover, or one still owned by a capturing object, is not treated as an immediately controllable survivor. The normal death path applies if no controllable survivor remains. No team life is charged for the handoff; losing the remaining character spends the normal life and restarts the team. A is retained as a normal jump input when no follower remains.

Automatic promotion releases the dead leader's capture mask/input locks and clears leader-only growth/shrink effects. It does not resize the survivor or move them to the death location. Manual A swapping continues to use the same role-exchange routine and its existing eligibility checks.

Debug Mode now defaults off. The title's 1P Start and the level-select launch path latch the actual A-held state before loading. Holding A at launch enables the existing B debug toggle; releasing it during loading does not lose permission. Permission persists through retries, stage transitions and paused A returning to World Entrance. An ordinary later menu launch explicitly disables it again. Holding A during ordinary gameplay or using paused A to return to the hub cannot unlock Debug Mode. Demos do not enable it. Holding A through loading was checked with an existing Sonic/Tails pair and did not change its starting leader.

No graphics, palette banks, SH2 code or SDRAM allocations changed. Native helpers occupy the existing extension gap before the MM archive; transition-loaded Combi data remains four-byte aligned. Debug permission reuses the existing persistent f_debugcheat flag rather than requiring new memory.

## Selected tests

Groups1/2/3 were selected. Group4 was not selected and was not run.

* **Build/resources:** native assembly passed with zero errors, ROM size/checksum verified independently, sound/SH2 bytes unchanged, Combi resident metadata unchanged/aligned and extension/archive boundaries valid. The existing empty Island_RasterFine4 include warning remains.
* **Takeover:** 32 native cases cover actual enemy/pit/drowning death routines, both existing leader orders, Knuckles/Tails, caught Knuckles and all four caught Sonic clones; exact survivor position/velocity/radii/identity; hurt survivors; waiting and recovery-flight followers; both characters dying and ordinary life loss; level initialization restoring the pair; capture locks and leader-size effects. Fifty existing native leader-swap/interaction cases pass with the dead-primary expectation updated to automatic takeover.
* **Live gameplay:** five pair configurations pass promotion without teleporting, continued movement, absence of the dead actor beyond the normal AI recovery delay, pause/resume retaining that absence, final-survivor death spending one team life, and restart restoring both characters. The long waits verify follower absence; they are not performance benchmarks.
* **Debug controls:** ordinary and A-held starts from both title and level select pass. Actual B toggles obey permission, gameplay A cannot enable debug, retries preserve the launch choice, paused A/B retain their navigation behavior, and a later ordinary launch revokes prior permission. An additional paired launch with A held throughout loading passes without an unintended leader swap.

Tests used isolated NTSC PicoDrive emulator processes. An initial multi-instance DLL test-harness failure was avoided by running each launch case in its own process; all final launch cases pass. Interactive Fusion/ares, physical hardware and PAL were not verified. NTSC busy/player/object/HUD/ring-loss/slope timing was not selected and is not claimed for this revision.

ROM SHA-256: `17b39f72e3cd6e33366b4128639bf1c3786983710f97c9b0b604355c5ad8afab`; checksum `$343A`. Structured evidence: `generated/partner-takeover-debug-verification.json`. Repeatable fixtures: `tools/test_death_takeover.py`, `tools/test_death_takeover_live.py`, `tools/test_debug_launch.py` and the updated `tools/test_leader_swap.py`.
