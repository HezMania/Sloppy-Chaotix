# Chaotix Techno Tower scenery

This is attraction 3 at source stage-table offset A8, installed separately from the Crackers tower. Normal builds read the editable local source export and never reimport reference material.

`import_cttz_scenery.py` explicitly extracts the original 20 stage/time records, palette controllers, raster pointer programs and 2048-byte tile-animation atlas. `build_cttz_scenery.py` resolves editable tile IDs through the runtime remap and compiles VDP commands; all animation pixels remain in native RAM during gameplay.

Native memory ownership is exclusive to zone6: 9000..97FF is the animation atlas; 9F20..9FFF is raster workspace. The first196 bytes contain49 signed16.16 accumulators, followed by previous camera X, update clock, initialization word, direction byte202, source StageFlagsC/D bytes203/204, persistent animation-deletion byte205 and constant-zero raster word208. FFA0..BF holds initialization/animation clocks; FF9F is the atlas-ready flag. F650..F67F is the palette cursor buffer: normal controller uses bytes0..5 and the separate direction controller uses6..14. Colors are native CRAM15/31 and24/25/26 respectively. The renderer independently owns the original RGB555 object colors.

The initializer preserves the original signed DIVS remainder when seeding fractional scroll positions. Camera changes update source49-long scroll state, and per-update day/night rates drive the appropriate layers. All224 Hscroll rows are generated using the original pointer programs. Native vertical tracking uses this engine's actual foreground camera, approaches the source one-fifth target by at most16 pixels per update, and respects the source pause flag. Source event/camera scripts remain the native objects' responsibility.

Direction changes reuse the original independent palette clocks. A zero direction suspends only its controller. StageFlagsD bit3 suspends both controllers, while StageFlagsC bit3 permanently deletes the tile animator until stage entry and freezes background vertical movement.

`build_cttz_music.py` converts the original Electoria into the existing S3K driver. It retains bass, lead, two harmony parts and FM6's independent offbeat part. FM5's additional lower harmony is omitted to reserve FM6 hardware for S1/S2 DAC percussion. The four original PWM streams become a fixed composite DAC score with a3840-tick loop; the three PSG parts retain their original envelopes through existing resident driver IDs. Music8B is used; Music8A remains the title song.

Source parity and physical VDP tests are in `test_cttz_scenery.py`; music-loop and ring/1-up/power-up restoration checks are in `test_cttz_music.py`. Release results must be attached to the final immutable ROM hash; build success alone is not a timing claim.
