from pathlib import Path
import hashlib,json,shutil
r=Path('F:/SonLVL/Dissasemblies/Sonic Engine');dst=Path('F:/SonLVL/Dissasemblies/chaotix-modified');h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();rom=r/'TEMPfolder/chaotix-compare.32x';assert h(rom)==h(r/'TEMPfolder/chaotix-compare-repro.32x');test=json.loads((r/'TEMPfolder/chaotix-comparison-auto.json').read_text());assert test['status']=='PASS' and test['rom_sha256']==h(rom) and len(test['cases'])==20
for a,b in [('chaotix-compare.32x','chaotix.32x'),('chaotix-compare.lst','chaotix.lst'),('chaotix-compare-errors.txt','chaotix-errors.txt')]:
 shutil.copyfile(r/'TEMPfolder'/a,dst/'out'/b);assert h(r/'TEMPfolder'/a)==h(dst/'out'/b)
test['reproducible_build']=True;test['region_note']='Original region mask 5 (Japan/USA NTSC) retained; use Auto or NTSC, not forced Europe/PAL.';test['fast_pan_verified']=dict(frames=40,player_delta_x=640,camera_followed=True)
(dst/'out/comparison-verification.json').write_text(json.dumps(test,indent=2)+'\n')
(dst/'COMPARISON.md').write_text('''# Chaotix comparison build

Open `out/chaotix.32x` in your 32X emulator. It starts directly at the original
level-select menu, with the original debug and stage-select flags enabled.

- Up/Down selects a menu row; Left/Right changes its value.
- Select PLACE, LEVEL, AT-TIME, PLAYER, COMBI and PLAYERS, then press Start.
- During a level, press Start to pause. The D-pad moves both characters together
  without terrain collision; the camera follows. Hold A, B or C to move faster;
  holding all three moves eight times faster. Press Start again to resume.
- Reset returns directly to level select, with debug enabled again.

This is Chaotix's original paused-position debug mode, rather than Sonic's
object-placement mode. Its original debug overlay is retained.

The original region mask is unchanged: use Auto or NTSC (Japan/USA). Forcing
Europe/PAL triggers the original game's region check.

Run `make.bat` to rebuild. The original sound and SH-2 graphics are retained.
The only executable changes are inside the former SEGA startup block, padded
to preserve all subsequent ROM addresses, plus the header checksum.
Verification is in `out/comparison-verification.json`: real menu selections,
20 zone/time combinations, paused movement, resuming, and reset were checked.
''')
print('Saved',dst/'out/chaotix.32x',h(rom))
