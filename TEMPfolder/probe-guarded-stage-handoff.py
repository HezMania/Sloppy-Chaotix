import sys
from pathlib import Path
sys.path.insert(0,str(Path.cwd()/'tools'))
"""Read-only live stage-handoff trace around the first wrong-bank object pose."""
import json,os,re,struct,sys
from collections import deque
from pathlib import Path
import test_32x_sonic as player
import test_egg_barrier as t
ROOT=t.ROOT;listing=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text()
def at(n):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',listing,re.M)[1],16)-0x06000000
original=player.emulator.Core.run;history=deque(maxlen=40);video=0

def observe(c,phase):
 if c.word(0xfe10)!=0x300:return
 ch=t.state_chunks(c);ram=t.swapped(ch[36])
 def val(n):return struct.unpack_from('>I',ram,at(n))[0]
 def records(n,count):return [list(struct.unpack_from('>3H',ram,at(n)+i*6))for i in range(min(count,4))]if count<=128 else []
 count=c.word(0xf590);fc=val('ObjectFrameCount');cc=val('ObjectCommittedCount')
 row=dict(video=video,phase=phase,guard_skips=c.word(0xf5ac),native_mode=c.byte(0xf600),restart=c.word(0xfe02),native_frame=c.word(0xfe04),camera=[c.word(0xf700),c.word(0xf704)],native_count=count,native_previous=c.word(0xf592),native_dirty=c.word(0xf594),native_stage=hex(c.word(0xf5b0)<<16|c.word(0xf5b2)),native_poses=[[c.word(0xc800+i*6+j*2)for j in range(3)]for i in range(min(count,4))],stage=hex(val('StageFrame')),stage_committed=hex(val('StageCommitted')),worker=val('ObjectWorkerStatus'),bank=val('ObjectArtBank'),frame_count=fc,committed_count=cc,frame=records('ObjectFrame',fc),committed=records('ObjectCommitted',cc),packed=ram[at('PackedFrame'):at('PackedFrame')+16].hex())
 history.append(row)
 if row['bank']==2 and (fc>128 or any((r[2]&255)==93 for r in row['frame'])):
  (ROOT/'TEMPfolder/stage-handoff-trace.json').write_text(json.dumps(list(history),indent=2)+'\n')
  (ROOT/'TEMPfolder/stage-handoff-native.bin').write_bytes(bytes(c.byte(i)for i in range(65536)))
  print('WRONG_BANK_HANDOFF',json.dumps(row),flush=True)
  raise AssertionError('Captured first SSZ/BBZ pose handoff')

def watched(c,n):
 global video
 for _ in range(n):
  observe(c,'before');original(c,1);video+=1;observe(c,'after')
player.emulator.Core.run=watched

"""Causal control: do not publish a newly selected zone before its restart.

ROM-only test wrapper; keeps all ordinary player/motion/occlusion assertions.
"""
import json,os,struct,subprocess,sys
from pathlib import Path
import test_32x_sonic as player
import test_egg_barrier as t
ROOT=t.ROOT;original_init=player.emulator.Core.__init__;instances=[]
def init(core,*args,**kwargs):
 image=bytearray(player.emulator.test_rom());entry=t.addr('Mars_Publish');prefix=bytes(image[entry:entry+10]);assert prefix[:4]==bytes.fromhex('48e7fff8'),prefix.hex()
 stem=ROOT/'TEMPfolder/restart-publish-guard';origin=0xdfb00
 stem.with_suffix('.asm').write_text(f''' org ${origin:X}
 dc.b {','.join('$%02X'%v for v in prefix[:4])}
 tst.w ($FFFFFE02).w
 bne.s guard_return
 dc.b {','.join('$%02X'%v for v in prefix[4:])}
 jmp (${entry+10:X}).l
 guard_return:
 addq.w #1,($FFFFF5AC).w
 movem.l (sp)+,d0-d7/a0-a4
 rts
''')
 r=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert not r.returncode,r.stdout+r.stderr
 body=stem.with_suffix('.bin').read_bytes();assert len(body)<128
 image[origin:origin+len(body)]=body;struct.pack_into('>HI',image,entry,0x4ef9,origin)
 struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
 player.emulator.test_rom=lambda:bytes(image);original_init(core,*args,**kwargs);instances.append(core)
player.emulator.Core.__init__=init
try:
 result=player.scenario('auto');print('RESTART_GUARD_PASS '+json.dumps(result),flush=True)
 (ROOT/'TEMPfolder/restart-publish-guard-proof.json').write_text(json.dumps(result,indent=2)+'\n')
except BaseException:
 __import__('traceback').print_exc()
 if instances:print('GUARD_SKIPS',instances[0].word(0xf5ac),flush=True)
 sys.stdout.flush();sys.stderr.flush();os._exit(1)
sys.stdout.flush();os._exit(0)
