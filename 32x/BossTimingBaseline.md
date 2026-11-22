# Long boss timing baseline

Candidate: `TEMPfolder/boss-cttz-copy16.32x`.
SHA256: `44ff10d1845fd6e1205c9f3cbf8cf6d8985e01cff8b435379e1c6b2a360ecaf6`.
These are implementation diagnostics, not release acceptance.

`tools/test_boss_unserialized_timing.py` observes the actual native framebuffer
bank latch once per VBlank. It does not save or load emulator state. Its small
interrupt cost remains inside the measured interval. Source controllers and
both player state machines run; flash timers protect a stationary observer.
All windows below contain 1,800 video frames after entry settles. Strict
acceptance remains at least 1,798 updates and presentations, maximum hold one.

| Encounter | Gameplay updates | Physical presentations | Maximum hold | HUD timeouts |
|---|---:|---:|---:|---:|
| Existing Egg Barrier | 1800 | 1523 | 174 | 0 |
| Botanic Base | 1743 | 1532 | 92 | 0 |
| Speed Slider | 1474 | 325 | 118 | 0 |
| Amazing Arena | 1800 | 1682 | 8 | 0 |
| Techno Tower | 1293 | 542 | 226 | 686 |
| Weaponized Selector | 1800 | 1800 | 0 | 0 |
| Metal Sonic Kai | 1800 | 1545 | 12 | 0 |

Selector passes the ordinary window, but six actual 32-ring bursts fail:
1,758 updates, 1,503 presentations, maximum hold 60. The test observes all
32 live ring actors and all 32 native ring draw records. It does not replace
the boss controller or remove attacks to obtain those counts.

Amazing Arena's shorter 600-frame control passes 600/600 with no hold; its
longer failure demonstrates why a short entry check is insufficient.

Reports are `32x/generated/test-boss-unsaved-{encounter}-1-1800.json` and
`test-boss-unsaved-6-1-1800-rings.json`. The observer's twelve bytes moved to
`FF7FF0..FF7FFB` to avoid the experimental pipeline control region. No published
ROM was changed. The new menu entries remain disabled until the selected
correctness and performance checks pass.
