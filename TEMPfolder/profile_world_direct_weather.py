import os,sys,struct,subprocess
from pathlib import Path
sys.path.insert(0,'tools');from test_32x_sonic import address
root=Path.cwd();base=root/'TEMPfolder/world-fast-md.32x';os.environ['ENGINE_TEST_LISTING']=str(root/'TEMPfolder/world-release3.lst');os.environ['ENGINE_TEST_SH2_LISTING']=str(root/'TEMPfolder/world-release3-sh2.lst');b=bytearray(base.read_bytes());free=0x7fd00;assert b[free:free+256]==b'\xff'*256
text=f''' org ${free:X}
 move.w d0,-(sp)
 jsr (${address('FindFreeObj'):X}).l
 beq.w allocated
 addq.l #2,sp
 andi #$FB,ccr
 rts
allocated:
 move.w (sp)+,d0
 move.l #${address('World_Obj274'):X},(a1)
 move.b d0,$2C(a1)
 cmpi.b #8,d0
 bne.s cloud
 move.l #${address('World_Star'):X},(a1)
 bra.s done
cloud:
 cmpi.b #12,d0
 bne.s done
 move.l #${address('World_Cloud'):X},(a1)
done:
 ori #4,ccr
 rts
''';stem=root/'TEMPfolder/world-direct-weather-probe';stem.with_suffix('.asm').write_text(text);p=subprocess.run([str(root/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True,text=True);assert p.returncode==0,p.stdout+p.stderr
payload=stem.with_suffix('.bin').read_bytes();b[free:free+len(payload)]=payload;struct.pack_into('>HI',b,address('World_SpawnProgram'),0x4ef9,free);struct.pack_into('>H',b,0x18e,sum(struct.unpack('>'+str((len(b)-512)//2)+'H',b[512:]))&65535);out=stem.with_suffix('.32x');out.write_bytes(b);p=subprocess.run([sys.executable,'tools/test_world_busy.py','auto','2','1','cabinet'],capture_output=True,text=True,env=dict(os.environ,WORLD_TEST_ROM=str(out)));print(p.stdout,p.stderr)
