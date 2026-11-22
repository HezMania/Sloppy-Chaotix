import os,sys,struct,subprocess
from pathlib import Path
sys.path.insert(0,'tools');from test_32x_sonic import address
root=Path.cwd();base=root/'TEMPfolder/world-direct-children-probe.32x';os.environ['ENGINE_TEST_LISTING']=str(root/'TEMPfolder/world-release3.lst');os.environ['ENGINE_TEST_SH2_LISTING']=str(root/'TEMPfolder/world-release3-sh2.lst');b=bytearray(base.read_bytes());start,end=address('World_ShadowActive'),address('World_Arch');text=f''' org ${start:X}
 cmpi.w #304,($FFFFF700).w
 bhs.w yes
 move.w ($FFFFFFE8).w,d0
 andi.w #6,d0
 cmpi.w #6,d0
 beq.w yes
 andi #$FE,ccr
 rts
yes:ori #1,ccr
 rts
''';stem=root/'TEMPfolder/world-camera-shadow-probe';stem.with_suffix('.asm').write_text(text);p=subprocess.run([str(root/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True,text=True);assert p.returncode==0,p.stdout+p.stderr
payload=stem.with_suffix('.bin').read_bytes();assert len(payload)==end-start;b[start:end]=payload;struct.pack_into('>H',b,0x18e,sum(struct.unpack('>'+str((len(b)-512)//2)+'H',b[512:]))&65535);out=stem.with_suffix('.32x');out.write_bytes(b);p=subprocess.run([sys.executable,'tools/test_world_busy.py','auto','2','1','cabinet'],capture_output=True,text=True,env=dict(os.environ,WORLD_TEST_ROM=str(out)));print(p.stdout,p.stderr)
