import os,sys,json,subprocess
from pathlib import Path
r=Path.cwd();rom=r/'TEMPfolder/spring2-release7.32x';os.environ['SPRING_TEST_ROM']=str(rom);os.environ['ENGINE_TEST_LISTING']=str(rom.with_suffix('.lst'));sys.path.insert(0,str(r/'tools'))
import test_spring2 as t
from test_spring2 import Native,P,Q,O
n=Native('auto');c=n.c;c.word(0xFF84,1);n.spring(3)
n.actor(Q,1000,768,0,256,airborne=True);n.call('Spring2_Actor',a1=Q,d2=3072,d3=0)
print('STAND',c.word(Q+0x14),c.byte(Q+0x2A),c.byte(Q+0x41),c.byte(O+0x2A),n.sr&1,flush=True)
# Invoke the ACTUAL S1 SolidObject partner path on the new platform.
stem=r/'TEMPfolder/probe-spring-to-legacy';stem.with_suffix('.asm').write_text(f''' org $FFFFA700
 moveq #43,d1
 moveq #16,d2
 moveq #17,d3
 move.w #1000,d4
 jmp (${t.address('SolidObject'):X}).l
''')
p=subprocess.run([str(r/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert not p.returncode,p.stdout+p.stderr
for i,v in enumerate(stem.with_suffix('.bin').read_bytes()):c.byte(0xA700+i,v)
lookup=t.address;t.address=lambda name:0xFFFFA700 if name=='ProbeSolid'else lookup(name)
platform=O+74;n.blank(platform);n.long(platform,t.address('TTZ_Return'));c.byte(platform+5,2);c.byte(platform+4,0x84);c.byte(platform+7,32);c.word(platform+0x10,1000);c.word(platform+0x14,700)
c.word(Q+0x14,666);c.word(Q+0x1A,0);n.call('ProbeSolid',a0=platform,a1=Q)
print('ACTUAL_LEGACY_TRANSFER',c.word(Q+0x14),'OWNER',c.byte(Q+0x41),'OLDSPRING',c.byte(O+0x2A),flush=True)
before=c.word(Q+0x14);n.call('Spring2_Actor',a1=Q,d2=3072,d3=0)
print('TRANSFER',before,c.word(Q+0x14),'OWNER',c.byte(Q+0x41),'OLDSPRING',c.byte(O+0x2A),flush=True)
os._exit(0)
