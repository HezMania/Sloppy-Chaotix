import os,sys,re,struct,subprocess
from pathlib import Path
sys.path.insert(0,'tools');from test_32x_sonic import address
image=bytearray(Path(os.environ['MM_TEST_ROM']).read_bytes());code=Path('TEMPfolder/MM Fast Placement Scan.asm').read_text();asm=' org $7F000\n'
for token in sorted(set(re.findall(r'\b(v_\w+|object_size|obRespawnNo|respawn_addr|MM_ShouldSpawnPlacement|OPL_MakeItem)\b',code))):asm+=f'{token} equ ${address(token):X}\n'
asm+=code;name='TEMPfolder/mm-placement-fast-candidate';Path(name+'.asm').write_text(asm);p=subprocess.run(['asm68k.exe','/p','/o','ae-',name+'.asm,'+name+'.bin,,'+name+'.lst'],capture_output=True);assert not p.returncode,p.stdout
raw=Path(name+'.bin').read_bytes();assert len(raw)<0xf00;assert image[0x7f000:0x7f000+len(raw)]==b'\xff'*len(raw);image[0x7f000:0x7f000+len(raw)]=raw;listing=Path(name+'.lst').read_text();entry=int(re.search(r'^([0-9A-F]{8})[^\n]*\bMM_ScanPlacements:',listing,re.M)[1],16)
# Replace only the final scan entry; MM is the only tall level in this fixture.
start=address('BBZ_LoadObjects');pattern=bytes.fromhex('0C50FFFF');at=image.index(pattern,start,start+700);struct.pack_into('>HI',image,at,0x4ef9,entry);struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535);Path(name+'.32x').write_bytes(image);print('helper',len(raw),'at',hex(at))
