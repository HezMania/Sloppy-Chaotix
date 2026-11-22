import os,sys,struct,subprocess
from pathlib import Path
sys.path.insert(0,'tools');from test_32x_sonic import address
r=Path.cwd();os.environ['ENGINE_TEST_LISTING']=str(r/'TEMPfolder/world-release7.lst');b=bytearray((r/'TEMPfolder/world-release7.32x').read_bytes());free=0x7f800;assert set(b[free:free+512])=={255}
text=f''' org ${free:X}
 jsr (${address('World_AllFinished'):X}).l
 beq.w done
 move.w ($FFFF9FA4).w,d0
 bset d0,($FFFF9FAD).w
try:
 moveq #1,d2
 moveq #6,d0
 and.w ($FFFFFFE8).w,d0
 bne.w evening
 moveq #-1,d2
 bra.w step
evening:
 cmpi.w #4,d0
 bne.w step
 jsr (${address('RandomNumber'):X}).l
 lsr.w #4,d0
 andi.w #3,d0
 move.w d0,d2
 addq.w #1,d2
step:
 add.w d2,($FFFF9FA4).w
 move.w ($FFFF9FA4).w,d0
 bpl.w upper
 moveq #4,d0
upper:
 cmpi.w #5,d0
 bcs.w check
 moveq #0,d0
check:
 move.w d0,($FFFF9FA4).w
 move.b d0,($FFFFFFCE).w
 lea ($FFFFFFC8).w,a1
 cmpi.b #6,(a1,d0.w)
 bne.w selected
 bra.w try
selected:bclr d0,($FFFF9FAD).w
done:rts
''';stem=r/'TEMPfolder/world-evening-fixed-probe';stem.with_suffix('.asm').write_text(text);p=subprocess.run([str(r/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True,text=True);assert p.returncode==0,p.stdout+p.stderr
payload=stem.with_suffix('.bin').read_bytes();b[free:free+len(payload)]=payload;struct.pack_into('>HI',b,address('World_AdvanceIndex'),0x4ef9,free);struct.pack_into('>H',b,0x18e,sum(struct.unpack('>'+str((len(b)-512)//2)+'H',b[512:]))&65535);out=stem.with_suffix('.32x');out.write_bytes(b)
p=subprocess.run([sys.executable,'tools/test_world_native_contracts.py','auto'],capture_output=True,text=True,env=dict(os.environ,WORLD_TEST_ROM=str(out)));(r/'TEMPfolder/world-evening-fixed-native-proof.log').write_text(p.stdout+p.stderr);print(p.stdout,p.stderr);sys.exit(p.returncode)
