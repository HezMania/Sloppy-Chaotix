import os,sys,struct,subprocess
from pathlib import Path
sys.path.insert(0,'tools');from test_32x_sonic import address
r=Path.cwd();os.environ['ENGINE_TEST_LISTING']=str(r/'TEMPfolder/world-release6.lst');b=bytearray((r/'TEMPfolder/world-release6.32x').read_bytes());free=0x7fa00;assert set(b[free:free+256])=={255}
text=f''' org ${free:X}
 move.w ($FFFFF700).w,d1
 andi.w #$FF80,d1
 subi.w #128,d1
 move.w ($FFFFF704).w,d3
 andi.w #$FF80,d3
 subi.w #128,d3
 move.w $20(a0),d0
 sub.w d1,d0
 cmpi.w #896,d0
 bhs.s current
 move.w $26(a0),d0
 sub.w d3,d0
 cmpi.w #608,d0
 blo.s keep
current:
 move.w $10(a0),d0
 sub.w d1,d0
 cmpi.w #896,d0
 bhs.s delete
 move.w $14(a0),d0
 sub.w d3,d0
 cmpi.w #608,d0
 bhs.s delete
keep:rts
delete:jmp (${address('World_Delete'):X}).l
''';stem=r/'TEMPfolder/world-lifetime-probe';stem.with_suffix('.asm').write_text(text);p=subprocess.run([str(r/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True,text=True);assert p.returncode==0,p.stdout+p.stderr
payload=stem.with_suffix('.bin').read_bytes();b[free:free+len(payload)]=payload;struct.pack_into('>HI',b,address('World_Display')+4,0x4ef9,free);struct.pack_into('>H',b,0x18e,sum(struct.unpack('>'+str((len(b)-512)//2)+'H',b[512:]))&65535);stem.with_suffix('.32x').write_bytes(b)
s=(r/'TEMPfolder/world_claw_backtrack_probe.py').read_text().replace("p.with_suffix('.lst')","Path('TEMPfolder/world-release6.lst').resolve()").replace('world-release6.32x','world-lifetime-probe.32x');(r/'TEMPfolder/world_claw_backtrack_fixed.py').write_text(s)
