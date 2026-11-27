"""Actual SH2 LRU prototype plus original decoder; isolated state, not timing."""
import ctypes as C,hashlib,json,os,random,re,struct,subprocess,sys,traceback
from pathlib import Path
import test_spring2 as f
from simulate_cttz_cache_holes import SortedHoles
R=Path(__file__).resolve().parents[1]

def chunks(state):
 out={};at=12
 while at+5<len(state):
  k,n=struct.unpack_from('<BI',state,at);at+=5;out[k]=(at,n);at+=n
 return out

def swapped(b):
 out=bytearray(len(b));out[::2]=b[1::2];out[1::2]=b[::2];return out

def main():
 integrated=os.environ.get('BOSS_LRU_INTEGRATED')=='1'
 listing=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text()
 def lab(n):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',listing,re.M)[1],16)
 bg=lab('BGTexture');prefix=lab('StageMaskSpace');src=bg+0x2000;cmd=bg+0x9000
 n=f.Native('auto',executor_address=0xa600);c=n.c
 c.dll.retro_serialize_size.restype=C.c_size_t;length=c.dll.retro_serialize_size();buf=C.create_string_buffer(length);assert c.dll.retro_serialize(buf,length)
 initial=bytes(buf.raw);parts=chunks(initial);off,amount=parts[36];base=swapped(initial[off:off+amount])
 source=bytearray();keys=[]
 sizes=(1,3,4,5,7,8,12,15,16,20,28,32,40,64,80,128,256,400,832,900,1056,2048,2940,4000)
 for i,size in enumerate(list(sizes)*4+[1]*70):
  value=i+1;source.extend(bytes((-len(source))%4));source.extend(struct.pack('>HH',size,value));key=src+len(source);stream=bytearray([0]);remaining=size
  while remaining:
   run=min(remaining,128);stream.extend((run-1,value));remaining-=run
  source.extend(stream);keys.append((key,size,value))
 assert len(source)<0x5000
 controls=('SSZCachedCount','SSZCachedEnd','SSZCachedSources','SSZCacheFirstEnd','SSZCacheFirstBase','SSZCacheFirstBytes','SSZCacheTailOffset','SSZCacheCapacity','MirroredObjectSource','ObjectArtBank')
 eq='\n'.join(f'{x}: equ ${lab(x):X}'for x in controls)
 target=lab('SSZDecodePose')if integrated else 0x0603f200
 program=f''' org $0603F450
{eq}
Entry:
 mov.w #$F0,r0
 ldc r0,sr
 mov.l #$FFFFFE92,r1
 mov #$11,r0
 mov.b r0,@r1
 mov.l #${cmd:X},r6
TestLoop:
 mov #0,r14
 mov.l @r6,r9
 mov #-1,r0
 cmp/eq r0,r9
 bf NotDone
 bra TestDone
 nop
NotDone:
 tst r9,r9
 bt Reset
 mov.l @(4,r6),r4
 mov #1,r3
 mov.l @(8,r6),r0
 mov.l #${lab('PresentedFrames'):X},r1
 mov.l r0,@r1
 mov r4,r2
 mov #57,r13
 mov.l #${target:X},r0
 jsr @r0
 nop
 mov r13,r0
 cmp/eq #57,r0
 bf BadABI
 mov r3,r0
 cmp/eq #1,r0
 bf BadABI
 mov.l @(4,r6),r0
 cmp/eq r4,r0
 bf BadABI
 mov.l r9,@(12,r6)
 mov.l #$0603FF00,r0
 cmp/eq r0,r15
 bt StackOK
 mov #6,r14
 bra SaveResult
 nop
BadABI:
 mov #7,r14
 bra SaveResult
 nop
StackOK:
 bsr Validate
 nop
 bra SaveResult
 nop
Reset:
 mov.l #SSZCacheFirstBytes,r0
 mov.l @(4,r6),r1
 mov.l r1,@r0
 mov.l @(8,r6),r2
 add r1,r2
 mov.l #SSZCacheCapacity,r0
 mov.l r2,@r0
 mov.l #SSZCacheFirstBase,r0
 mov.l @(16,r6),r1
 mov.l r1,@r0
 mov.l #SSZCacheTailOffset,r0
 mov.l @(20,r6),r1
 mov.l r1,@r0
 mov.l #$20000000+ObjectArtBank,r0
 mov.l @(12,r6),r1
 mov.l r1,@r0
 mov #0,r1
 mov.l #SSZCachedCount,r0
 mov.l r1,@r0
 mov.l #SSZCachedEnd,r0
 mov.l r1,@r0
 mov.l #SSZCacheFirstEnd,r0
 mov.l r1,@r0
SaveResult:
 mov.l #SSZCachedCount,r0
 mov.l @r0,r1
 mov.l r1,@(16,r6)
 mov.l #SSZCachedEnd,r0
 mov.l @r0,r1
 mov.l r1,@(20,r6)
 mov.l #SSZCacheFirstEnd,r0
 mov.l @r0,r1
 mov.l r1,@(24,r6)
 mov.l r14,@(28,r6)
 tst r14,r14
 bf TestDone
 add #32,r6
 bra TestLoop
 nop
 lits
Validate:
 mov.l #SSZCachedCount,r0
 mov.l @r0,r5
 mov #32,r0
 cmp/hi r0,r5
 bf CountOK
 mov #1,r14
 rts
 nop
CountOK:
 tst r5,r5
 bt ValidDone
 mov.l #SSZCachedSources,r7
EntryLoop:
 mov.l @r7,r1
 mov.l #${src+4:X},r0
 cmp/hs r0,r1
 bf BadKey
 mov.l #${src+len(source):X},r0
 cmp/hs r0,r1
 bt BadKey
 mov r1,r0
 add #-4,r0
 mov.w @r0,r2
 extu.w r2,r2
 mov.w @(2,r0),r0
 extu.b r0,r4
 mov.l @(4,r7),r8
 mov r8,r0
 tst #3,r0
 bf BadPointer
 mov r8,r3
 add r2,r3
 mov.l #SSZCacheFirstBase,r0
 mov.l @r0,r10
 cmp/hs r10,r8
 bf TailBounds
 mov.l #SSZCacheFirstBytes,r0
 mov.l @r0,r11
 add r10,r11
 cmp/hi r11,r3
 bf DataCheck
TailBounds:
 mov.l #SSZCacheTailOffset,r0
 mov.l @r0,r10
 mov.l #${bg:X},r0
 add r0,r10
 cmp/hs r10,r8
 bf BadPointer
 mov.l #SSZCacheCapacity,r0
 mov.l @r0,r11
 mov.l #SSZCacheFirstBytes,r0
 mov.l @r0,r1
 sub r1,r11
 add r10,r11
 cmp/hi r11,r3
 bt BadPointer
DataCheck:
 tst r2,r2
 bt BadKey
 mov r8,r3
PixelCheck:
 mov.b @r3+,r0
 extu.b r0,r0
 cmp/eq r4,r0
 bf BadPixel
 dt r2
 bf PixelCheck
 add #8,r7
 dt r5
 bf EntryLoop
ValidDone:
 rts
 nop
BadKey:
 mov #2,r14
 rts
 nop
BadPointer:
 mov #3,r14
 rts
 nop
BadPixel:
 mov #4,r14
 rts
 nop
 lits
TestDone:
 mov.l #$2603F6E0,r0
 mov #1,r1
 mov.l r1,@r0
Halt: bra Halt
 nop
Slave:
 mov.w #$F0,r0
 ldc r0,sr
 bra Halt
 nop
 lits
'''
 stem=R/f'TEMPfolder/cache-sh2-unit-{os.getpid()}';stem.with_suffix('.asm').write_text(program)
 p=subprocess.run([str(R/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+',str(stem.with_suffix('.asm').relative_to(R))+','+str(stem.with_suffix('.bin').relative_to(R))+',,'+str(stem.with_suffix('.lst').relative_to(R))],cwd=R,capture_output=True);assert not p.returncode,p.stdout+p.stderr
 code=stem.with_suffix('.bin').read_bytes();assert len(code)<0x290,len(code)
 helper=Path(os.environ.get('BOSS_LRU_HELPER_SOURCE',str(R/'TEMPfolder/rejected-cttz-cache-lru.asm'))).read_text().replace('        bra SSZDecodeInto','        mov.l #SSZDecodeInto,r0\n        jmp @r0')
 names=controls+('PresentedFrames','BGTexture','SSZDecodeInto')
 helper_stem=R/f'TEMPfolder/cache-lru-helper-{os.getpid()}'
 helper_stem.with_suffix('.asm').write_text('\n'.join(f'{x}:equ ${lab(x):X}'for x in names)+'\n org $0603F200\n'+helper)
 result=subprocess.run([str(R/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+',str(helper_stem.with_suffix('.asm').relative_to(R))+','+str(helper_stem.with_suffix('.bin').relative_to(R))+',,'+str(helper_stem.with_suffix('.lst').relative_to(R))],cwd=R,capture_output=True);assert not result.returncode,result.stdout+result.stderr
 helper_code=helper_stem.with_suffix('.bin').read_bytes();assert len(helper_code)<=0x250,len(helper_code)
 text=stem.with_suffix('.lst').read_text();slave=int(re.search(r'^([0-9A-F]+)[^\n]*\bSlave:',text,re.M)[1],16)
 configs=[(16,0,13,0),(16,16,13,1),(32,64,13,2),(64,4,13,3),(5632,88,13,4),(22016,88,13,5),(1024,64,13,6)]
 results=[]
 for first,tail,bank,seed in configs:
  particle=first==5632;firstbase=prefix+(16384 if particle else 0);tailoff=72712 if first in(5632,22016)else 0x8000;tailbase=bg+tailoff
  model=SortedHoles(first,tail);rng=random.Random(seed)
  physical=lambda pos:firstbase+pos if pos<100000 else tailbase+pos-100000
  high=gap=0
  available=[k for k in keys if k[1]<=max(first,tail)]
  queries=[available[rng.randrange(len(available))]for _ in range(500)]
  if seed==6:queries=keys[-70:]*3
  commands=bytearray(struct.pack('>8I',0,first,tail,bank,firstbase,tailoff,0,0));expected=[]
  for i,(key,size,value) in enumerate(queries):
   age=65520+i//5;miss=model.use(key,size,age);pos=next(p for k,p,n,a in model.entries if k==key);ptr=physical(pos)
   if miss:
    end=(pos if pos<100000 else first+pos-100000)+((size+3)&~3);high=max(high,end)
    if pos<100000:gap=max(gap,end)
   commands.extend(struct.pack('>8I',key,size,age,0,0,0,0,0));expected.append((ptr,len(model.entries),high,gap,0))
  commands.extend(struct.pack('>8I',0xffffffff,0,0,0,0,0,0,0));assert len(commands)<0x8000
  ram=bytearray(base)
  if not integrated:ram[0x3f200:0x3f200+len(helper_code)]=helper_code
  ram[0x3f450:0x3f450+len(code)]=code;ram[src&0x3ffff:(src&0x3ffff)+len(source)]=source;ram[cmd&0x3ffff:(cmd&0x3ffff)+len(commands)]=commands;ram[0x3f6e0:0x3f6e4]=bytes(4)
  for begin,size in ((firstbase,first),(tailbase,tail)):
   begin&=0x3ffff;ram[begin-16:begin]=b'\xc3'*16;ram[begin:begin+size]=b'\x5a'*size;ram[begin+size:begin+size+16]=b'\xc3'*16
  before=bytes(ram);state=bytearray(initial);state[off:off+amount]=swapped(ram)
  # PicoDrive primary sh2.h/sh2_pack: R[16],PC,PPC,PR,SR. IRQs stay masked.
  # https://github.com/libretro/picodrive/blob/master/cpu/sh2/sh2.h
  for kind,pc,sp in ((26,0x0603f450,0x0603ff00),(29,slave,0x0603fb00)):
   at,_=parts[kind];struct.pack_into('<I',state,at+60,sp);struct.pack_into('<I',state,at+64,pc);struct.pack_into('<I',state,at+68,pc);struct.pack_into('<I',state,at+76,0xf0)
  assert c.dll.retro_unserialize(C.create_string_buffer(bytes(state)),len(state))
  c.run(1200);assert c.dll.retro_serialize(buf,length);raw=buf.raw;at,sz=chunks(raw)[36];actual=swapped(raw[at:at+sz]);assert struct.unpack_from('>I',actual,0x3f6e0)[0]==1,('SH2 unit did not finish',first,tail,bank)
  for i,wanted in enumerate(expected):
   got=struct.unpack_from('>5I',actual,(cmd&0x3ffff)+(i+1)*32+12)
   if got!=wanted:
    (R/'TEMPfolder/cache-sh2-failure.ram').write_bytes(actual)
    print('queries',queries[:i+1],flush=True)
   assert got==wanted,('Actual SH2 allocator/model/data',first,tail,bank,i,got,wanted)
  allowed=bytearray(0x40000)
  regions=[(firstbase&0x3ffff,first),(tailbase&0x3ffff,tail),(cmd&0x3ffff,len(commands)),(0x3f6e0,4),(0x3fe00,0x100)]
  regions += [(lab(x)&0x3ffff,512 if x=='SSZCachedSources'else 4)for x in controls]
  regions.append(((lab('MirroredObjectSource')&0x3ffff)+8,4));regions.append((lab('PresentedFrames')&0x3ffff,4))
  count=struct.unpack_from('>I',actual,lab('SSZCachedCount')&0x3ffff)[0];assert count==len(model.entries)
  for i,(key,pos,size,age)in enumerate(model.entries):
   assert struct.unpack_from('>2I',actual,(lab('SSZCachedSources')&0x3ffff)+i*8)==(key,physical(pos))
   assert struct.unpack_from('>2H',actual,(lab('SSZCachedSources')&0x3ffff)+256+i*4)==(size,age)
  for begin,size in regions:allowed[begin:begin+size]=b'\1'*size
  bad=[i for i,(x,y)in enumerate(zip(before,actual))if x!=y and not allowed[i]];assert not bad,('Unexpected SDRAM/canary write',list(map(hex,bad[:12])))
  assert actual[src&0x3ffff:(src&0x3ffff)+len(source)]==source
  results.append(dict(first=first,tail=tail,bank=bank,cases=len(queries),evictions=model.evictions,age_wrap_covered=True,sorted_capacity_age_exact=True,actual_data_and_canaries=True))
 report=dict(passed=True,rom_sha256=hashlib.sha256(n.image).hexdigest(),actual_SH2_relocated_LRU_prototype=not integrated,production_gate_integrated=integrated,cases=sum(x['cases']for x in results),configurations=results,no_new_BSS=True,metadata_and_data_canaries=True,all_retained_pixels_checked_after_every_call=True,scope='Isolated actual SH2 functional allocator proof; CPUs/IRQs controlled, no NTSC performance claim')
 (R/'32x/generated/test-cttz-cache-lru-sh2.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)



