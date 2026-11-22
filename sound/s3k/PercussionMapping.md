# Imported Chaotix percussion: temporary scratch muting

The Sonic 2 scratch sample (`dS2Scratch`, command `$A3`) was used as a stand-in for Chaotix PWM `pSplash` and `pElecHiHat`. Those substitutions caused the repeated Metropolis-style scratch in many imported scores, particularly `$8B` (Electoria).

The BBZ, SSZ and shared AA/other-zone converters now omit those unsupported hits instead of substituting the scratch. Muted hits are removed before choosing among simultaneous percussion voices, so an overlapping kick/snare/tom/clap still plays. The remaining original Sonic 1/2 percussion mappings and all source FM/PSG parts remain in place. No replacement sample was invented, and the original Sonic 2 scratch PCM/table entry remains available for legitimate future use.

Eleven generated tracks previously contained scratch commands: `$83`, `$84`, `$86`, `$89`, `$8B`, `$8D`, `$94`, `$95`, `$96`, `$97`, and `$9A`. All generated tracks are now free of those commands. `$85` is the control: its complete prefix/loop DAC schedule is identical before and after muting because the unsupported hits in its source never won the simultaneous-drum priority. Its existing drum part is unchanged.

Selected tests: both build/mapping and audio groups. The sound and native builds pass, with no changes to game code or artwork from the combined seamless-catcher candidate apart from music data and the Z80 music-pointer table. All original S1/S2 sample bytes are unchanged. Twelve isolated real-Z80 audio cases cover one complete DAC loop for every formerly affected track and `$85`; no `$A3` request occurs, PCM output remains audible, FM parts keep advancing, and twelve ring-sound interruptions per track preserve melody playback. Audio captures for comparison are `generated/music-8B-scratch-check.wav` and `generated/music-85-scratch-check.wav`.

The audio checker examines progress across all five FM parts: Moonrise and the boss cue have short FM1 bass phrases, so FM1 pointer variety alone is not a meaningful test of their melodies. No timing limits were altered. These are audio checks, not NTSC gameplay benchmarks.

Evidence: `../../32x/generated/music-scratch-matrix.json`, `../../32x/generated/combi-seamless-music-resources.json` and the per-track scratch reports. Fixtures: `../../tools/test_music_scratch.py`, `../../tools/test_music_scratch_matrix.py`, `../../tools/verify_combi_seamless_music.py`.

Published ROM SHA-256: `2096fd63565d3522bf262ccfb4a74b4d603c5ade55e0b54d568317c1734cdb63`; checksum `$A08C`.
