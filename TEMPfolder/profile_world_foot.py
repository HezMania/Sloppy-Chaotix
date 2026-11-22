import os,sys,struct,subprocess
from pathlib import Path
sys.path.insert(0,'tools');from test_32x_sonic import address
root=Path.cwd();os.environ['ENGINE_TEST_LISTING']=str(root/'TEMPfolder/world-release4.lst');b=bytearray((root/'TEMPfolder/world-release4.32x').read_bytes());free=0x7fc00;assert b[free:free+128]==b'\xff'*128
text=f''' org ${free:X}
 move.w #2872,d0
 move.w #188,d1
 moveq #0,d2
 move.b $1E(a1),d2
 sub.w d2,d1
 jmp (${address('CTTZ_SnapActor'):X}).l
''';stem=root/'TEMPfolder/world-foot-probe';stem.with_suffix('.asm').write_text(text);p=subprocess.run([str(root/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True,text=True);assert p.returncode==0,p.stdout+p.stderr
payload=stem.with_suffix('.bin').read_bytes();b[free:free+len(payload)]=payload;struct.pack_into('>HI',b,address('World_HoldActor'),0x4ef9,free);struct.pack_into('>H',b,0x18e,sum(struct.unpack('>'+str((len(b)-512)//2)+'H',b[512:]))&65535);stem.with_suffix('.32x').write_bytes(b)
s=(root/'TEMPfolder/world_roulette_probe4b.py').read_text().replace("p.with_suffix('.lst')","Path('TEMPfolder/world-release4.lst').resolve()").replace('world-release4.32x','world-foot-probe.32x');(root/'TEMPfolder/world_roulette_foot.py').write_text(s)
