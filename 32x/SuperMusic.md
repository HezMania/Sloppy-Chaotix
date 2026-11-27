# Sonic 2 Super Sonic music

The source is the neighboring Sonic 2 disassembly's `sound/music/Supersonic.bin` (SHA-256 `490912bc3819d85da17dfb3f46a5d408e983d884d27562ece51628a2d03088b2`). `tools/build_super_music.py` expands its original Saxman stream, visits every command byte and relocates all channel/call/loop/jump pointers through the existing SMPS conversion macros.

The port retains all five FM voices and parts, the active PSG melody, the original two silent PSG tracks, and Sonic 2's original kick/snare samples. PSG envelopes 4 and 9 are byte-identical to the existing Sonic 1 envelopes, so their existing Z80 copies are reused. FM operator ordering and carrier attenuation bits are converted for S3K; the original notes, rests, transpositions, detune, panning and tempo remain the source data.

External command `$D7` maps to internal song `$23`. The score is stored in the existing fixed boss sound bank at physical `$5A30B..$5A5FD`, accessed through the 32X-enabled fixed ROM mirror. The Z80 driver remains 8192 bytes. No graphics SDRAM, actor palette slots or per-frame 68000 cartridge transfers are added by the music.

Successful Super transformation starts the track. Ordinary level, boss and invincibility-restoration commands keep Super music active; one-up, drowning, stage-clear, title and game-over retain their normal priority. One-up restoration uses the sound driver's existing saved track state. Reversion resolves the current zone, Amazing Arena mode, World Entrance/catcher context or boss encounter and restores that song, allowing active invincibility or drowning to take precedence.

`tools/test_super_music.py` checks the integrated candidate's real transformation, source channel activity, lead looping, non-silent PCM, kick/snare commands, ring/hit/checkpoint interruptions, one-up return, invincibility restoration, leader swapping, water restoration, ring expiry and hub reversion. Its result is stored in `sound/s3k/generated/test-super-music.json`; the captured preview is `sound/s3k/generated/super-sonic-preview.wav`.
