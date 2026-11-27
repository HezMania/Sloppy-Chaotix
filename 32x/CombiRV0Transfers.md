# Combi Catcher live transfer addresses

The catcher loads character data once at delivery, retaining the current hub
and displayed frame. Its source tables run on the 68000 in the RV0 fixed ROM
window, but each transfer record is consumed by the SH2. Source addresses in
those records must be physical cartridge offsets plus `$02000000`, rather
than 68000 CPU addresses plus `$02000000`.

For example, the affected build emitted `$028A81F4` for an owned copy source.
That lies outside the SH2's 4 MiB cartridge window. The same data is physically
at `$281F4`, so the valid SH2 source is `$020281F4`. Invalid copies allowed
native gameplay to continue while the sprite renderer stopped after delivery.

`build_combi_banks.py` now emits `CombiBankPhysical`, subtracting `$880000`
when its metadata is assembled into the fixed CPU window. It uses that offset
for owned copy sources. The source address of `CombiWaterPointerValue` and the
water-plan pointer stored inside it receive the same normalization. Native
`Combi_Clone*` labels retain their CPU addresses for normal 68000 reads.

There are no new banks, artwork, palette slots, or SDRAM destinations. All four
existing transfer lists retain their destinations and sizes. This remains a
delivery-time load; no per-frame cartridge artwork transfers were added.

`test_combi_rom_records.py` audits the actual assembled copy records, SDRAM
bounds, terminators, embedded pointer and checksum. `combi_sprite_liveness.py`
checks that presentation and native movement resume after delivery. It is a
correctness check using visual snapshots, not a full-speed timing test.

The selected build, visual and gameplay results are recorded in
`TEMPfolder/combi-mapping-results.md`. NTSC timing was not selected for this
pass, and Fusion/ares/real-hardware verification is separate.
