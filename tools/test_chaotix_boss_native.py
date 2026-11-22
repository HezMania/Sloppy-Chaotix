"""Selected native boss adapter checks in the full console, not timing tests.

Pins ENGINE_TEST_ROM/LISTING. The RAM mailbox executor lives at A600 so it
cannot overlap the persistent source player/camera proxies A240..A3BF.
"""
import hashlib,itertools,json,os,struct,subprocess,sys,traceback
from pathlib import Path
import test_spring2 as fixture
ROOT=Path(__file__).resolve().parents[1]
P,Q=fixture.P,fixture.Q
PROXY=0xA280

def main():
 n=fixture.Native('auto',executor_address=0xA600);c=n.c
 cases=0
 for native,(x,y),velocity,rolling,air in itertools.product((P,Q),((32,64),(0x1234,0x678),(0x7000,0x1000)),(-0x1000,-0x123,0,0xF00),(False,True),(False,True)):
  n.actor(native,x,y,velocity,-velocity,rolling=rolling,airborne=air)
  n.long(native,0xFFFFA600 if native==P else fixture.address('TTZ_Return'))
  c.byte(native+0x20,fixture.address('id_Roll')if rolling else 0)
  c.word(native+0x12,0x89AB);c.word(native+0x16,0xCDEF)
  n.call('CB_SyncOne',a0=PROXY,a1=native)
  assert n.readlong(PROXY+8)==n.readlong(native+0x10)
  assert n.readlong(PROXY+12)==n.readlong(native+0x14)
  assert n.readlong(PROXY+0x18)==(velocity<<8)&0xFFFFFFFF
  assert n.readlong(PROXY+0x1C)==(-velocity<<8)&0xFFFFFFFF
  assert c.byte(PROXY+0x22)==c.byte(native+0x1F)
  assert c.byte(PROXY+0x23)==c.byte(native+0x1E)
  assert bool(c.byte(PROXY+0x25)&1)==(not air)
  assert bool(c.byte(PROXY+0x25)&16)==rolling
  tx=((x+3)<<16)|0x1234;ty=((y-2)<<16)|0x5678
  n.long(PROXY+8,tx);n.long(PROXY+12,ty)
  n.long(PROXY+0x18,0xFFFAB000);n.long(PROXY+0x1C,0x00034000)
  c.byte(PROXY+7,0xE if rolling else 2)
  n.call('CB_CommitOne',a0=PROXY,a1=native)
  assert n.readlong(native+0x10)==tx and n.readlong(native+0x14)==ty
  assert c.word(native+0x18)==0xFAB0 and c.word(native+0x1A)==0x0340
  assert bool(c.byte(native+0x33))==rolling
  assert bool(c.byte(native+0x2A)&2)==air
  cases+=1
 # One shared source transaction must retain carries, bounce velocities and
 # control/ground state for both actors until the object pass commits it.
 frame_cases=0
 c.byte(0xFF8D,2)
 c.word(fixture.address('CB_NativePlayer')&65535,P)
 c.word(fixture.address('CB_NativePartner')&65535,Q)
 synced=fixture.address('CB_FrameSynced')&65535
 for grounded,held,bounce in itertools.product((False,True),(False,True),(-0xC00,0x800)):
  for i,native in enumerate((P,Q)):
   n.actor(native,0x300+i*64,0x180+i*32,0,0,airborne=not grounded)
   n.long(native,0xFFFFA600 if native==P else fixture.address('TTZ_Return'))
  n.call('CB_SyncPlayers')
  expected=[]
  for i,proxy in enumerate((PROXY,PROXY+64)):
   tx=((0x340+i*64)<<16)|0x1234;ty=((0x160+i*32)<<16)|0x5678
   n.long(proxy+8,tx);n.long(proxy+12,ty)
   n.long(proxy+0x18,0xFFFAB000);n.long(proxy+0x1C,(bounce<<8)&0xFFFFFFFF)
   c.byte(proxy+0x25,1 if grounded else 0);c.byte(proxy+7,0xE if held else 4)
   expected.append((tx,ty))
  c.byte(synced,1);n.call('CB_EndFrame')
  assert c.byte(synced)==0,'End-of-frame transaction remained pending'
  for native,(tx,ty)in zip((P,Q),expected):
   assert n.readlong(native+0x10)==tx and n.readlong(native+0x14)==ty
   assert c.word(native+0x18)==0xFAB0 and c.word(native+0x1A)==bounce&65535
   assert bool(c.byte(native+0x2A)&2)==(not grounded)
   assert bool(c.byte(native+0x33))==held
  before=[n.snapshot(actor)for actor in(P,Q)]
  n.long(PROXY+8,0x12345678);n.long(PROXY+64+12,0x23456789)
  n.call('CB_EndFrame')
  assert before==[n.snapshot(actor)for actor in(P,Q)],'Inactive transaction wrote stale source proxies'
  frame_cases+=1
 # Source camera offsets differ from the native camera struct. Check both
 # directions explicitly, including source right/left and bottom/top order.
 pairs=((0,0xF700),(0x10,0xF704),(8,0xF72A),(0xA,0xF728),(0xC,0xF72E),(0xE,0xF72C))
 for i,(offset,native)in enumerate(pairs):c.word(native,0x120+i*0x111)
 n.call('CB_SyncCamera')
 for i,(offset,native)in enumerate(pairs):assert c.word(0xA340+offset)==0x120+i*0x111
 for i,(offset,native)in enumerate(pairs):c.word(0xA340+offset,0x240+i*0x111)
 n.call('CB_CommitCamera')
 for i,(offset,native)in enumerate(pairs):assert c.word(native)==0x240+i*0x111
 # Query descriptors remain source-ID data, backed by writable chunk RAM.
 for encounter,size,maskx,masky,shift,stem in ((6,7040,0x1FFF,0x3FF,6,'Selector'),(7,2944,0x7FF,0x7FF,4,'Kai')):
  c.byte(0xFF8D,encounter)
  try:n.call('CB_InitCameraMetadata')
  except AssertionError:
   # Transition-only decompression can span display frames. This is not a
   # gameplay timing threshold; wait for this same call without rerunning it.
   c.run(30)
   assert c.word(0xA3D2)==c.word(0xA3D0), 'Transition metadata decompression stalled'
  expected=(ROOT/f'artunc/Chaotix Boss Arenas/{stem} Source Chunks.bin').read_bytes()
  assert bytes(c.byte(0x6000+i)for i in range(size))==expected
  assert c.word(0xA344)==maskx and c.word(0xA354)==masky and c.byte(0xA346)==shift
  assert n.readlong(0xA364)==0xFFFF6000
  n.long(PROXY,fixture.address('TTZ_Return'))
 # Exercise the coupled original-ID and compact-collision chunk edit.
 stem=ROOT/f'TEMPfolder/boss-write-native-{os.getpid()}'
 stem.with_suffix('.asm').write_text(f" org $FFFFA680\n move.w ($FFFFA3E0).w,d1\n move.w ($FFFFA3E2).w,d7\n jmp (${fixture.address('CB_WriteSourceBlock'):X}).l\n")
 result=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True)
 assert not result.returncode,result.stdout+result.stderr
 for i,value in enumerate(stem.with_suffix('.bin').read_bytes()):c.byte(0xA680+i,value)
 lookup=fixture.address;fixture.address=lambda label:0xFFFFA680 if label=='CB_WriteFixture'else lookup(label)
 edits=0
 for encounter,stem in ((6,'Selector'),(7,'Kai')):
  c.byte(0xFF8D,encounter);n.call('CB_InitCameraMetadata')
  chunks=struct.unpack('>256H',(ROOT/f'artunc/Chaotix Boss Arenas/{stem} ChunkRemap.bin').read_bytes())
  blocks=struct.unpack('>1024H',(ROOT/f'artunc/Chaotix Boss Arenas/{stem} BlockRemap.bin').read_bytes())
  chunk_ids=[i for i,v in enumerate(chunks)if v!=0xFFFF][:8]
  block_ids=[i for i,v in enumerate(blocks)if v!=0xFFFF][:8]
  for chunk,block,flags in itertools.product(chunk_ids,block_ids,(0,0xC00,0x7000,0xFC00)):
   offset=chunk*128+14;word=block|flags
   c.word(0xA3E0,offset);c.word(0xA3E2,word)
   n.call('CB_WriteFixture',a0=0x6000)
   expected=blocks[block]|(word&0xC00)|((word&0xC000)>>2)|((word&0x3000)<<2)
   assert c.word(0x6000+offset)==word
   assert c.word(chunks[chunk]*128+14)==expected,(stem,chunk,block,flags)
   edits+=1
 report=dict(rom_sha256=hashlib.sha256(n.image).hexdigest(),native_actor_proxy_cases=cases,paired_frame_carry_bounce_cases=frame_cases,camera_field_roundtrips=6,original_mutable_chunk_banks=2,synchronized_chunk_edits=edits,mailbox_code='A600',gameplay_or_timing_not_established=True)
 (ROOT/'32x/generated/chaotix-boss-native-adapters.json').write_text(json.dumps(report,indent=2)+'\n')
 print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
