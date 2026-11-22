"""Failure-only live cache watch during the unchanged ordinary player fixture."""
import json,os,re,struct,sys
from collections import deque
from pathlib import Path
import test_32x_sonic as player
import test_egg_barrier as b
ROOT=b.ROOT;listing=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text()
def at(n):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',listing,re.M)[1],16)-0x06000000
original=player.emulator.Core.run;loaded=False;video=0;history=deque(maxlen=20)
expected=(ROOT/'32x/generated/ssz-object-bank-packed.bin').read_bytes()[:32]
def watched(self,n):
 global loaded,video
 for _ in range(n):
  original(self,1);video+=1
  if self.word(0xfe10)!=0x300 or self.byte(0xf600)!=12:continue
  chunks=b.state_chunks(self);ram=b.swapped(chunks[36])
  def word(n):return struct.unpack_from('>I',ram,at(n))[0]
  head=bytes(ram[at('BGTexture'):at('BGTexture')+32])
  row=dict(video=video,native=self.word(0xfe04),bank=word('ObjectArtBank'),status=word('ObjectWorkerStatus'),count=word('SSZCachedCount'),end=word('SSZCachedEnd'),firstEnd=word('SSZCacheFirstEnd'),capacity=word('SSZCacheCapacity'),header=head.hex())
  history.append(row)
  if row['bank']==2 and row['capacity']==34472 and head==expected:loaded=True
  if loaded and row['bank']==2 and head!=expected:
   (ROOT/'TEMPfolder/player-cache-first-corruption.json').write_text(json.dumps(list(history),indent=2)+'\n')
   (ROOT/'TEMPfolder/player-cache-first-corruption-sh2.bin').write_bytes(ram)
   for kind in(26,29):(ROOT/f'TEMPfolder/player-cache-first-corruption-{kind}.bin').write_bytes(chunks[kind])
   print('FIRST_CORRUPTION',json.dumps(row),flush=True)
   raise AssertionError('First immutable SSZ header corruption captured')
player.emulator.Core.run=watched
try:
 print(json.dumps(player.scenario('auto')),flush=True)
except BaseException:__import__('traceback').print_exc();sys.stdout.flush();sys.stderr.flush();os._exit(1)
sys.stdout.flush();os._exit(0)
