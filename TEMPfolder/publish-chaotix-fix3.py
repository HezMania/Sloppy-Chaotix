from pathlib import Path
import hashlib,json,shutil,subprocess
r=Path('F:/SonLVL/Dissasemblies/Sonic Engine');dst=Path('F:/SonLVL/Dissasemblies/chaotix-modified');h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();rom=r/'TEMPfolder/chaotix-compare3.32x';reports=[]
for name,count in [('chaotix-comparison3-auto',100),('chaotix-comparison3-long-auto',5),('chaotix-comparison3-two-player-auto',5)]:
 v=json.loads((r/'TEMPfolder'/(name+'.json')).read_text());assert v['status']=='PASS' and v['rom_sha256']==h(rom) and len(v['cases'])==count;reports.append(v)
shutil.copyfile(r/'TEMPfolder/chaotix-compare3-main.asm',dst/'src/main.asm')
command=[str(dst/'bin/asm68k.exe'),'/p','/o','ae-,l.,ow+,m+','main.asm,../out/chaotix-comparison-fixed.32x,,../out/chaotix.lst']
build=subprocess.run(command,cwd=dst/'src',capture_output=True,text=True);(dst/'out/chaotix-errors.txt').write_text(build.stdout+build.stderr);assert build.returncode==0 and '0 error(s)'in build.stdout,build.stdout
subprocess.run([str(r/'fixheadr.exe'),str(dst/'out/chaotix-comparison-fixed.32x')],check=True)
assert h(dst/'out/chaotix-comparison-fixed.32x')==h(rom)
shutil.copyfile(dst/'out/chaotix-comparison-fixed.32x',dst/'out/chaotix.32x')
shutil.copyfile(dst/'out/chaotix-comparison-fixed.32x',dst/'out/chaotix-comparison-menu-fixed.32x')
video=json.loads((r/'TEMPfolder/chaotix-comparison3-menu-video.json').read_text());assert video['status']=='PASS' and video['rom_sha256']==h(rom)
manifest=dict(status='PASS',revision=3,rom_sha256=h(rom),rebuilt_from_published_source=True,original_gameplay_and_sh2_preserved=True,complete_original_boot_initialization=True,original_controller_setup=True,original_title_menu_display_cleanup=True,menu_video=video,ares_visual_verification=False,main_stage_time_cases=100,extended_normal_play_cases=5,extended_frames_per_case=1800,two_player_cases=5,emulator='PicoDrive libretro',region='NTSC Auto',reports=reports)
(dst/'out/comparison-verification.json').write_text(json.dumps(manifest,indent=2)+'\n')
(dst/'COMPARISON.md').write_text('''# Chaotix comparison build (revision 3)

Open `out/chaotix-comparison-menu-fixed.32x` (also available as
`out/chaotix-comparison-fixed.32x` and `out/chaotix.32x`). Reload the ROM
fresh; do not restore save states from earlier revisions.

The original SEGA hardware/audio/renderer initialization and the entire original
title initialization run before level select. The original title-to-menu
display cleanup now also runs: it clears the title priority mode and scroll
data before the MD text menu is drawn. The title's original
controller configuration and stack reset are also retained. The intro and
title presentation are skipped; debug and stage select remain enabled.

- Up/Down selects a menu row; Left/Right changes its value; Start launches.
- In a level, Start pauses. D-pad moves both characters without collision,
  with the camera following. A, B or C increases speed; all three give 8x speed.
- Start resumes normal play. Reset returns directly to level select.

This is the original paused-position debug mode, not object-placement mode.
Use Auto/NTSC (Japan/USA); the original region restriction is unchanged.
Run `make.bat` to rebuild `out/chaotix.32x`.

Verification: `out/comparison-verification.json`. PicoDrive NTSC checks cover
normal running/jumping, moving and resuming from debug, and reset across all
25 main stages and four times of day (100 combinations). Menu tests verify
all six text rows, changing selections, reset, and the actual 32X video-mode
register with the title priority bit cleared. Direct ares visual verification
was blocked by the desktop capture tool; it is not claimed here. Five additional
30-second normal-play cases and five two-player cases passed. The published
source was rebuilt and its ROM matched the tested cartridge exactly. Original
level gameplay, sound and SH-2 binaries remain unchanged. Executable changes
are limited to unused intro presentation code and the title handoff, with all
subsequent ROM addresses preserved, plus the header checksum.
''')
print('Published revision 3',h(rom))
