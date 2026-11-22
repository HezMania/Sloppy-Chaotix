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
try:print(json.dumps(player.scenario('auto')),flush=True)
except BaseException:__import__('traceback').print_exc();sys.stdout.flush();sys.stderr.flush();os._exit(1)
sys.stdout.flush();os._exit(0)
