# Egg arena collision ownership

The Egg encounter uses MM5's original foreground. Its source layout has 40 decorative chunks and 68 solid chunks. MM's classified runtime layout keeps decorative IDs 0..39 and puts solid IDs 128..195. Ordinary MM owns the full chunk allocation.

Mode2 instead owns native RAM `$FF3C00..$FF5FFF` as two immutable frame slots. This starts at chunk 120. The old Egg collision ID 128 addressed `$FF4000`, which is also slot0's MD stream. In 3F1D, actual capture records replaced the expected right-floor word `$F002` with `$0004`; other floor words became VDP command fields. The visible terrain remained correct because MM renders compiled artwork rows rather than reading these collision words. A real rightward-input negative fell through and died at X=4029,Y=311.

`MM_UnpackChunks` now copies the exact 68 solid chunk definitions into previously unused IDs 40..107 during Egg/MM5 transition loading. The 8,704-byte destination is `$FF1400..$FF35FF`. It ends before chunk 120 and leaves `$FF3600..$FF3BFF` clear of frame slots. Original classified high IDs remain in the visual layout and compiled row archive; neither artwork nor visual lookup tables change.

Egg-only collision queries translate valid IDs 128..195 to40..107. The generated MM floor/wall sensors, background nearest-tile adapter and lost-ring height lookup share this translation. Other encounters retain their old chunk addresses. Collision shapes, solidity, flips, signed-height math and actor response code remain original. Returned tile addresses refer to the relocated collision copy. No per-frame floor clamp or invisible collision surface is added.

The source generator asserts that all Egg collision definitions end below chunk 120. If global MM classification falls back to unclassified IDs after asset edits, no classified copy/translation is emitted; the original MM5 maximum ID must still remain below 120. Current classification is enabled. Source guard changes assemble to the exact 78 helper bytes in the tested candidate.

The source MM ring-height cache remains at `$FF6400..$FF6BFF`; it is outside both the compact collision allocation and Mode2 frame slots. The copy executes before owned gameplay starts. It preserves SR, D0, A0 and A1 and leaves the original unpacker's other outputs intact.

## Validation

Candidate SHA256: `05409DC408B68D0233A6DFDA91C4A6439433A5D6366C0EC791583B6331FAB4E9`.

- Build/resource: candidate assets and sound ownership checks pass. The current helper source reassembles byte-identically to the candidate.
- Gameplay: all six modes 0..5 pass actual slow walking, running, right-edge jumping and landing. Paired modes exercise both ports. Every case compares all 8,704 collision bytes before and after repeated physical presentations. Boss health, phases, actors and player physics are unchanged; flash timers are held only to isolate terrain from boss damage.
- Negative: the archived 3F1D rightward-input diagnostic reproduces the corrupt high chunk and death.
- Performance: not tested; the user selected groups 1, 2 and 3 for this change. No NTSC claim is made.
- Actual Fusion/ares GUI floor traversal remains a separate validation step.
