# Speed Slider boss rendering ownership

The retail boss is hybrid. Original bank86/87 sprites and color121 masks use
the 32X. The stationary machinery uses 29 Mega Drive sprite pieces from
`unk_9D22DA`. The animated shutter uses six original mapping frames at
`9D2294/229A/22A0/22B6/22C2/22CE`, each with one or two pieces. Both use the
176-tile Nemesis atlas `Art_9D2388` and native CRAM cycling. Treating those
six-byte mappings as four-byte 32X compounds skipped them.

`CB_AppendSSZMD` appends those original pieces to the native frame-owned SAT.
It runs only for the SSZ encounter's matching actors, obeys the original
79-sprite limit, and consumes no persistent RAM. The existing SSZ arena atlas
already owns tiles436..611 (VRAM3680..4C7F), byte-identical to the retail art.
Standalone entry skips the retail PLC initialization, so the helper uses the
importer's `CB_SSZ_BossArtTile` instead of the actor's uninitialized tile base.
No new asset bank, artwork, or per-frame cartridge art transfer is added.
The shutter is emitted before the fixed machinery, matching the actual
retail SAT ordering so its lower sprite indices win native overlap.

Retail's `loc_8AD886` also replaces foreground art with `Art_948CEE` and a
background region with `ArtBGB_SpeedSlider45MD` before installing the boss
arena mappings. The arena importer now applies both loads before compaction.
Omitting those loads made the new mappings address unrelated level tiles.
Tile counts remain 436 terrain plus 176 machinery; compressed art grows
by 56 bytes. The RV0 linker reclaims 128 bytes of retired native-code staging
padding at 3B1B80..3B1BFF; the fixed CPU window and 4 MiB ROM size are unchanged.

Retail uses 32X PRI=1; the engine uses PRI=0. Source color121's through bit is
therefore cleared in the compiled bank and native palette updates, retaining
its exact RGB555 components. Other colors retain the engine's front priority.
This allows the original MD machinery to cover the silhouette mask. The
32X boss bank retains CLUT0..95 ownership and its existing SDRAM allocation;
player/common-object/HUD slots above95 remain separately owned.
Queued palette updates now keep the retail exact-count API separate from
the inclusive load API. The previous shared implementation wrote one extra
color during damage flashes and could overwrite the reveal mask at index121.

Retail's resource list loads bank87 at source color1, whereas the previous
export used96. Both bank87 frames are now decoded with the original loader's
base1; bank86 shapes and pixels are unchanged. The compiled bank still uses
45144 bytes and90 color slots. No substitute colors or artwork were created.

SSZ source depth is mapped in retail wire order. The specialized panel actor
uses the same priority80 bucket as the generic queue. Other encounters retain
their existing ordering. Generic boss kernels disable Egg Barrier's private
cockpit rendezvous, since they use their own parallel pose mailbox.

The follow-up retail review includes user-selected visual, gameplay and
strict NTSC checks. Timing failures remain failures; tile/pixel correctness
does not establish full-speed gameplay. See the follow-up results report.
