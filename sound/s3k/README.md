# S3K sound port



The game now runs the Sonic & Knuckles SMPS Z80 driver. The game remains an

ASM68K project; `tools/build_sound.py` assembles sound with the bundled AS tools

before the normal game build. Python 3 is required. No backup files are made.



## Corrections and compatibility



`fix_sndbugs = 1` in `driver.asm` enables the reference driver's optional fixes

as a coherent set. They include corrected pause/unpause channel traversal,

PSG/noise silencing, detune handling, FM3 frequency pointers, and safer envelope

reads. The set changes the driver's RAM layout; host addresses are therefore

exported by the sound build rather than hard-coded in the game.



The port also includes:



- Sonic 1 music and effects converted from editable SMPS source at build time,

  including tempo, PSG pitch, modulation, voice layout and little-endian pointers.

- A `$FF,$0A` command for Sonic 1's frame-based note fill. Native S3K `$E8` note

  fill keeps its normal behavior of multiplying by the channel tempo divider.

- The original Sonic 1 PSG envelopes, with hold terminators translated into S3K

  envelope jumps. This preserves sustained values rather than restarting them.

- Separate ring/right and ring/left slots for S3K's stereo ring alternation.

  Rings use their original FM4/FM5 accompaniment channels, never FM1–FM3.

  The preferred stereo side alternates; if another effect owns that channel,

  rings try the other side. If both are busy with non-ring effects, ring audio

  yields. Existing rolling/checkpoint/collapse effects retain their channels.

  Ownership is updated in SFX initialization; rapid rings can replace earlier

  rings, and music regains the borrowed channel after the ring finishes.

- Atomic host requests that wait for Z80 bus ownership; pause/resume and speed

  shoes use the new driver's variables. Music no longer runs on the 68000.

- `FixMusicAndSFXDataBugs = 1` for the imported effects' optional data correction.

- The stock S3K universal instrument bank for future music using shared voices.



The original Sonic 1 game sound numbers remain valid. The interface translates

them to the new driver. Removed zone music slots still select GHZ. `smpsClearPush`

is a no-op because the S1 push-sound latch belongs to the replaced driver;

`smpsStopSpecial` uses an ordinary S3K SFX stop.



## Drum samples



All sample payloads retain their original delta-compressed bytes. No S3K drum

samples replace them. S1's three sample payloads provide seven pitched entries;

S2's seven payloads provide seventeen entries. Both sets share one sample bank.



Use the names in `samples.asm` in DAC tracks:



| Notes | Samples |

|---|---|

| `$81`, `$82`, `$83` | S1 kick, snare, timpani |

| `$88`–`$8B` | S1 high through very-low timpani |

| `$A0`–`$B0` | S2 playlist, in original order |



S1's sample rates are adapted to the S3K DAC loop's integer rate settings; the

sample data are unchanged. S2's playlist rate settings are retained. The S1

music currently uses the S1 set; the S2 set is also available for new tracks.

Speed shoes use S3K's extra-update mechanism (approximately 25% faster), rather

than the old driver's song-specific tempo table.



## Layout and building



| Cartridge address | Contents |

|---|---|

| `$80000` | Music |

| `$88000` | Effects |

| `$90000` | DAC tables and S1/2 samples |

| `$98000` | SEGA PCM |



Techno Tower adds Crackers music Walkin as ID $82, using the retained S2 drums.
The cartridge is padded to $A0000 bytes.

Each bank must fit in `$8000` bytes. Build assertions detect overflow and overlap

with game data. The assembled 8192-byte Z80 RAM image is copied during startup;

its tables end before the driver's variable/track RAM. PAL tempo compensation

is enabled from the console region flag. All sound build products are generated

under `generated/`; intermediate AS listings and headers sit beside the sources.



Run `build.bat` normally. For the optional full-console test:



```

python tools/test_sound.py PATH_TO_GENESIS_PLUS_GX_LIBRETRO_DLL

```



The test instruments a separate generated ROM. It checks boot, GHZ, Debug Mode

and B toggle, music/effects, stereo rings, ring overlap with rolling/checkpoints/collapse,

1-up restoration, pause/resume, speed

shoes, all 24 drum entries, and PAL startup. It never patches `s1built.bin`.

Results are saved in `generated/test-report.json`. Emulator checks do not replace

listening and real-console testing.



## Provenance



- Runtime driver and universal voices: the local `Sonic 3k/Sound/Z80 Sound Driver.asm`

  (MarkeyJester, Linncaki, and Flamewing; see the original Sonic Retro skdisasm).

- Editable S1 music/effects and conversion macros: the local `s1disasm-AS/sound`

  sources. The macros retain their original permissive license notice.

- S1 samples: `s1disasm-AS/sound/dac/dpcm/generated`; S2 samples:

  `Sonic 2/sound/DAC`. SEGA PCM and original PSG envelopes come from Sonic Engine.

- AS and p2bin executables: `s1disasm-AS/build_tools/Windows-x86`. The AS license

  is included under `tools/as/COPYING`. The assembler compatibility macros came

  from `Sonic 3k/sonic3k.macrosetup.asm`.



Reference directories are not needed to build the port and were not modified.


## Sonic 2 spindash effects

Game sound IDs $D1/$D2 are Sonic 2's charge/release effects (original Sound60
and Sound3C), translated to the S3K command format with their original FM voices.
Charge uses the driver's rising spindash-rev pitch handling. The sound-test menu
can play both. Existing music, ring-channel ownership and S1/S2 drums are retained.

## Botanic Base music

Music ID $83 is Midnight Greenhouse, selected by Chaotix's Botanic Base stage
music table (original music ID 5). `music/BBZ Source.asm` and the source PSG
envelopes are local editable references. `tools/build_bbz_music.py` runs during
the sound build and generates `music/Mus83 - BBZ.asm` without reading neighboring
projects. Five principal FM tracks, all three PSG tracks and original voices are
retained. The extra delayed FM6 echo is omitted because this channel supplies
DAC percussion. Short portamento passages use one-way modulation ramps.

Four original PWM percussion streams are merged at their original event times
into one repeating DAC part, using the existing S2 kick, snare, clap, scratch,
tom and clap-pitch samples. Simultaneous events prefer snare, tom, kick, then
lighter accents; the original PSG noise part retains its hi-hat rhythm.
No Chaotix PWM sample bank or new PCM sample format is introduced. The existing
S1 drums and other S2 samples remain available to all other songs and effects.
Four source PSG envelopes occupy indices $31�$34 after the S1 envelopes.
Driver code/data end at $1B47, below the $1BF0 host-state boundary.

`tools/test_bbz_music.py` verifies selection in all five stages, complete DAC
loops, active/in-range melody tracks, call stack bounds, S1/S2 sample IDs,
ring continuity and 1-up/invincibility restoration in NTSC and PAL. Audio previews
are written under `generated/bbz-music-auto.wav` and `bbz-music-pal.wav`.

## Power-up music transitions

Song replacement preserves the active Speed Shoes modifier; an explicit stop
or a level-transition fade clears it. If new music interrupts an unfinished
fade, it starts at normal speed. The host speed commands update the 1-up's saved
tempo as well as the live tempo, without speeding up the 1-up itself. This keeps
a shoes timeout during a 1-up from restoring an expired modifier afterward.

The two unused Sonic 1 communication commands in the 1-up source were removed:
under S3K they overwrote the 1-up restore flag with 1. The actual fade/restore
command and all notes are unchanged. The timer/overlap regression is
tools/test_powerup_timers.py, using the shipping ROM and real monitor rewards.
