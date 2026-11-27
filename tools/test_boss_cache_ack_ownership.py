"""Actual prepared-pose ACK blocks cache replacement while Master owns pixels."""
import ctypes as C,json,os,re,struct,subprocess
from pathlib import Path
import test_boss_frame_pipeline as base
from test_cttz_cache_sh2 import chunks,swapped
R=base.ROOT;proof={}
def prepare(ctx):
 c=ctx['c'];sh=ctx['sh'];submit=ctx['submit'];snap=ctx['snap'];words=ctx['words']
 def edit(fn):
  c.dll.retro_serialize_size.restype=C.c_size_t;length=c.dll.retro_serialize_size();buf=C.create_string_buffer(length);assert c.dll.retro_serialize(buf,length)
  state=bytearray(buf.raw);at,size=chunks(state)[36];ram=bytearray(swapped(state[at:at+size]));fn(ram);state[at:at+size]=swapped(ram)
  assert c.dll.retro_unserialize(C.create_string_buffer(bytes(state)),length)
 symbols=Path(str(base.t.ROM.with_suffix(''))+'-symbols');listing=(symbols/'boss-cttz-kernel-0.lst').read_text()
 def private(n):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',listing,re.M)[1],16)
 ram,_,_=snap();bg=sh('BGTexture');kernel=json.loads((symbols/'boss-cttz-render-source.json').read_text())['kernel_offsets'][0]
 site=0x06000000+bg+kernel+private('BossMasterScaledJob');offset=private('BossParallelMasterOffset')
 stem=R/f'TEMPfolder/cache-ack-hold-{os.getpid()}'
 def assemble(source):
  stem.with_suffix('.asm').write_text(source)
  p=subprocess.run([str(R/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+',str(stem.with_suffix('.asm').relative_to(R))+','+str(stem.with_suffix('.bin').relative_to(R))+',,'+str(stem.with_suffix('.lst').relative_to(R))],cwd=R,capture_output=True);assert not p.returncode,p.stdout+p.stderr
  return stem.with_suffix('.bin').read_bytes()
 code=assemble(f''' org $0603F200
 mov.l #$2603F6E0,r0
Wait:mov.l @r0,r2
 tst r2,r2
 bt Wait
 mov.l @(12,r6),r2
 mov.l @(24,r6),r7
 mov.l #${offset:X},r0
 add r7,r0
 mov.l @r0,r7
 add r2,r7
 jsr @r7
 nop
 mov.l #${site+16:X},r0
 jmp @r0
 nop
 lits
''');assert len(code)<0x100
 jump=assemble(f''' org ${site:X}
 mov.l #$0603F200,r0
 jmp @r0
 nop
 lits
''');assert len(jump)<=12
 def install(ram):
  ram[0x3f200:0x3f200+len(code)]=code;ram[0x3f6e0:0x3f6e4]=bytes(4);ram[site&0x3ffff:(site&0x3ffff)+len(jump)]=jump
  for n,v in [('SSZCacheFirstBytes',900),('SSZCacheCapacity',900),('SSZCachedCount',0),('SSZCachedEnd',0),('SSZCacheFirstEnd',0)]:struct.pack_into('>I',ram,sh(n),v)
 edit(install)
 x=(words[6]&0x3fff)+160;y=(words[7]&0xfff)+100
 submit(0x6003,[x&65535,y&65535,0xc481,(x+60)&65535,0,0,y&65535,0xc483],0x6003)
 def held():
  for _ in range(30):
   ram,v,_=snap();workspace=bg+struct.unpack_from('>I',ram,bg+44)[0];mailbox=workspace+512
   if struct.unpack_from('>I',ram,mailbox)[0]==1:break
   c.run(1)
  assert v[7]==1 and not v[10],('Frame escaped held Master',v)
  assert struct.unpack_from('>I',ram,mailbox)[0]==1,('No prepared job owned by Master',hex(site),hex(mailbox),struct.unpack_from('>I',ram,mailbox)[0],struct.unpack_from('>I',ram,sh('ObjectWorkerStatus'))[0],struct.unpack_from('>I',ram,sh('SSZCachedCount'))[0],ram[sh('ObjectFrame'):sh('ObjectFrame')+36].hex(),hex(struct.unpack_from('<I',base.t.state_chunks(c)[26],64)[0]),hex(struct.unpack_from('<I',base.t.state_chunks(c)[29],64)[0]),hex(bg),ram[mailbox:mailbox+16].hex())
  assert struct.unpack_from('>I',ram,sh('SSZCachedCount'))[0]==1
  key,pointer=struct.unpack_from('>2I',ram,sh('SSZCachedSources'));length=struct.unpack_from('>H',ram,sh('SSZCachedSources')+256)[0]
  assert 0<length<=900
  image=ram[pointer&0x3ffff:(pointer&0x3ffff)+length];metadata=ram[sh('SSZCachedSources'):sh('SSZCachedSources')+384]
  c.run(12);later,_,_=snap()
  assert later[pointer&0x3ffff:(pointer&0x3ffff)+length]==image,'Unacknowledged source pixels overwritten'
  assert later[sh('SSZCachedSources'):sh('SSZCachedSources')+384]==metadata,'Next decode modified held cache metadata'
  assert struct.unpack_from('>I',later,mailbox)[0]==1
  edit(lambda memory:struct.pack_into('>I',memory,0x3f6e0,1))
  proof.update(held_video_frames=12,held_pose_bytes=length,held_source_key=key,master_mailbox_unacknowledged=True,cache_bytes_and_metadata_immutable=True,forced_cache_span=900,each_pose_individually_fits=True)
 return held
if __name__=='__main__':
 base.main('cttz',capture_hook=prepare)
 proof.update(passed=True,real_master_ack_then_ready_arm_physical_palette_commit=True,performance_not_established=True)
 (R/'32x/generated/test-boss-cache-ack-ownership.json').write_text(json.dumps(proof,indent=2)+'\n');print(json.dumps(proof))


