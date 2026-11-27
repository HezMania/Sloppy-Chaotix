"""Independent actualSH2 Palette16 vectors, ABI, overlap and ownership canaries.

Both CPUs/IRQs are explicitly parked through correctness-only state fixtures.
This is not a timing test. Source artwork and the working ROM remain untouched.
"""
import ctypes as C,hashlib,json,os,re,struct,subprocess,sys,traceback
from pathlib import Path
import test_spring2 as f
from test_cttz_cache_sh2 import chunks,swapped
R=Path(__file__).resolve().parents[1]
def main():
 cache_mode=os.environ.get('CTTZ_PALETTE16_CACHE_ENTRY')=='1';direct_expected=os.environ.get('CTTZ_PALETTE16_DIRECT')=='1'
 listing=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text();lab=lambda n:int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',listing,re.M)[1],16)
 n=f.Native('auto',executor_address=0xa600);c=n.c;c.dll.retro_serialize_size.restype=C.c_size_t;length=c.dll.retro_serialize_size();buf=C.create_string_buffer(length);assert c.dll.retro_serialize(buf,length)
 initial=bytes(buf.raw);parts=chunks(initial);off,amount=parts[36];base=swapped(initial[off:off+amount]);bg=lab('BGTexture');prefix=lab('StageMaskSpace');bank_at=f.address('CB_Bank_cttz');used=struct.unpack_from('>I',n.image,bank_at+28)[0];bank=n.image[bank_at:bank_at+used]
 assert used<72768 and bg+used<0x0603f200
 command=0x0603f680;result=0x0603f700
 program=f""" org $0603F200
Entry:
 mov.w #$F0,r0
 ldc r0,sr
 mov.l #$FFFFFE92,r0
 mov #$11,r1
 mov.b r1,@r0
 mov.l #${command:X},r1
 mov.l @(20,r1),r0
 mov.l #${lab('ObjectArtBank'):X},r7
 mov.l r0,@r7
 mov.l @r1,r9
 mov.l @(4,r1),r8
 mov.l @(8,r1),r2
 mov.l @(12,r1),r3
 mov.l @(16,r1),r4
 mov.l #$11223344,r1
 mov.l #$55667788,r6
 mov.l #$789ABCDE,r13
 mov.l #$0F1E2D3C,r14
 mov.l #$2468ACE0,r12
 mov.l #$4B5A6978,r11
 mov.l #$13572468,r0
 lds r0,mach
 mov.l #$24681357,r0
 lds r0,macl
 mov.l #${lab('SSZDecodePose'if cache_mode else'SSZDecodeInto'):X},r0
 jsr @r0
 nop
Returned:
 mov.l #${result:X},r0
 mov.l r1,@r0
 mov.l r3,@(4,r0)
 mov.l r4,@(8,r0)
 mov.l r6,@(12,r0)
 mov.l r8,@(16,r0)
 mov.l r9,@(20,r0)
 mov.l r12,@(24,r0)
 mov.l r13,@(28,r0)
 mov.l r14,@(32,r0)
 mov.l r15,@(36,r0)
 mov.l r11,@(60,r0)
 sts pr,r1
 mov.l r1,@(40,r0)
 sts macl,r1
 mov.l r1,@(44,r0)
 sts mach,r1
 mov.l r1,@(48,r0)
 stc sr,r1
 mov.l r1,@(56,r0)
 mov.l #$13579BDF,r1
 mov.l r1,@(52,r0)
Park:
 mov.l #$20004028,r0
 mov.w @r0,r0
 mov.l #$2000402C,r0
 mov.w @r0,r0
 bra Park
 nop
 lits
Slave:
 mov.l #$20004028,r0
 mov.w @r0,r0
 mov.l #$2000402C,r0
 mov.w @r0,r0
 bra Slave
 nop
 lits
"""
 stem=R/f'TEMPfolder/palette16-sh2-{os.getpid()}';stem.with_suffix('.asm').write_text(program);p=subprocess.run([str(R/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+',str(stem.with_suffix('.asm').relative_to(R))+','+str(stem.with_suffix('.bin').relative_to(R))+',,'+str(stem.with_suffix('.lst').relative_to(R))],cwd=R,capture_output=True);assert not p.returncode,p.stdout+p.stderr
 code=stem.with_suffix('.bin').read_bytes();assert len(code)<0x400;text=stem.with_suffix('.lst').read_text();entry=lambda k:int(re.search(r'^([0-9A-F]+)[^\n]*\b'+k+':',text,re.M)[1],16)
 colors=bytes((0,1,15,31,63,127,128,129,144,159,191,208,224,240,254,255));vectors=[]
 def add(tokens,odd=False):
  stream=bytearray();packed=bytearray()
  for kind,values in tokens:
   if kind=='run':count,value=values;assert 1<=count<=128;stream.extend((count-1,value));packed.extend([value]*count)
   else:
    assert 1<=len(values)<=128;stream.append(128+len(values)-1);stream.extend(values);packed.extend(values)
  size=len(packed)*2+int(odd);expected=bytearray([0x5a]*size);expected[:len(packed)]=packed;start=size-2*len(packed)
  for i,v in enumerate(packed):expected[start+i*2]=colors[v>>4];expected[start+i*2+1]=colors[v&15]
  vectors.append((bytes([1])+colors+stream,size,bytes(expected),'palette16'))
 for count in(1,2,3,7,8,15,16,31,63,127,128):
  for pair in(0,0x0f,0x80,0xab,0xff):add([('run',(count,pair))])
 for count in(1,2,3,7,16,127,128):add([('literal',bytes((i*37+11)&255 for i in range(count)))])
 add([('run',(128,0xab)),('literal',bytes(range(128))),('run',(7,0x55)),('literal',bytes((0x0f,0x80,0xff)))])
 for count in(1,2,7,127):add([('literal',bytes((i*17+3)&255 for i in range(count)))],True)
 # Original packed temporary completes before backwards expansion overlaps input.
 add([('literal',bytes((i*37+j)&255 for i in range(128)))for j in(3,7,11)]);overlap_vector=len(vectors)-1
 # Guard controls retain the original codec0 and four-entry codec2 dispatch.
 vectors.append((bytes((0,3,0xe1)),4,bytes([0xe1]*4),'codec0'))
 p4=bytes((0,127,128,255));vectors.append((bytes((2,))+p4+bytes((3,0x12)),8,bytes((127,128))*4,'codec2'))
 cases=[]
 for i,(source,size,wanted,kind)in enumerate(vectors):
  for area in('cache','unaligned','resident','overlap')if i==overlap_vector else('cache','unaligned'):
   for wet in(0,1):cases.append((i,area,wet,13))
 for i in(0,10,54,62):
  for b in(2,9):cases.append((i,'cache',0,b))
 cases=[(*x,False)for x in cases]
 if cache_mode:
  for i in(0,10,54,62):
   for wet in(0,1):cases.append((i,'cache',wet,13,True))
 if os.environ.get('CTTZ_PALETTE16_CASE_LIMIT'):cases=cases[:int(os.environ['CTTZ_PALETTE16_CASE_LIMIT'])]
 reports=[]
 for case,(index,area,wet,object_bank,hit)in enumerate(cases):
  source,size,wanted,kind=vectors[index];src=bg+0x1000
  dest=prefix+0x100+(area=='unaligned')
  if area=='resident':dest=bg+0x400
  if area=='overlap':dest=src+18
  key=src|(0x80000000 if wet else 0);ram=bytearray(base);ram[bg&0x3ffff:(bg&0x3ffff)+len(bank)]=bank
  di=dest&0x3ffff;si=src&0x3ffff
  ram[di-32:di+size+32]=b'\xc3'*32+b'\x5a'*size+b'\xc3'*32;ram[si:si+len(source)]=source
  if cache_mode:
   controls={'SSZCachedCount':int(hit),'SSZCachedEnd':((size+3)&~3)if hit else 0,'SSZCacheFirstEnd':((size+3)&~3)if hit else 0,'SSZCacheFirstBase':dest,'SSZCacheFirstBytes':(size+3)&~3,'SSZCacheTailOffset':used,'SSZCacheCapacity':(size+3)&~3}
   for label,value in controls.items():struct.pack_into('>I',ram,lab(label)&0x3ffff,value)
   ca=lab('SSZCachedSources')&0x3ffff;ram[ca:ca+512]=bytes(512)
   if hit:
    struct.pack_into('>II',ram,ca,key,dest);ram[di:di+size]=wanted;ram[si+1:si+17]=bytes(x^255 for x in colors)
   mi=lab('MirroredObjectSource')&0x3ffff;ram[mi:mi+12]=b'\xa4'*12
  ram[0x3f200:0x3f200+len(code)]=code;ram[0x3f680:0x3f698]=struct.pack('>6I',key,dest,size,size,1,object_bank);ram[0x3f700:0x3f740]=bytes(64)
  before=bytes(ram);state=bytearray(initial);state[off:off+amount]=swapped(ram)
  for typ,pc,sp in((26,entry('Entry'),0x0603ff00),(29,entry('Slave'),0x0603fb00)):
   at,_=parts[typ];struct.pack_into('<I',state,at+60,sp);struct.pack_into('<I',state,at+64,pc);struct.pack_into('<I',state,at+68,pc);struct.pack_into('<I',state,at+76,0xf0)
  if os.environ.get('CTTZ_PALETTE16_PROGRESS')=='1':print('CASE',case,index,area,wet,object_bank,hit,flush=True)
  assert c.dll.retro_unserialize(C.create_string_buffer(bytes(state)),length);c.run(3);assert c.dll.retro_serialize(buf,length);at,sz=chunks(buf.raw)[36];actual=swapped(buf.raw[at:at+sz])
  regs=struct.unpack_from('>14I',actual,0x3f700);assert regs[-1]==0x13579bdf,('SH2didnotfinish',case,index,area,wet,kind)
  assert actual[di:di+size]==wanted,('Palettepixels',case,index,area,wet,kind)
  expected=(0x11223344,size,1,0x55667788,dest,dest,0x2468ace0 if hit else 0xffffffff if wet else(src+1 if kind!='codec0'else 0),0x789abcde,0x0f1e2d3c,0x0603ff00,entry('Returned'),size if cache_mode or kind!='codec0'else 0x24681357,0x13572468,0x13579bdf)
  assert struct.unpack_from('>I',actual,0x3f738)[0]==(0xf0 if wet and not hit else 0xf1),('SR/T',case,wet,hex(struct.unpack_from('>I',actual,0x3f738)[0]))
  assert regs==expected,('DecoderABI',case,index,area,wet,kind,[(i,x,y)for i,(x,y)in enumerate(zip(regs,expected))if x!=y])
  fast=direct_expected and not hit and kind=='palette16'and object_bank==13 and not(size&1)and not(dest&1)and(dest>=bg+used or dest+size<=bg)
  expected_r11=0x4b5a6978 if hit else dest+size if fast or kind=='codec0'else dest
  assert struct.unpack_from('>I',actual,0x3f73c)[0]==expected_r11,('Actual direct/fallback entry',case,fast,hit,hex(struct.unpack_from('>I',actual,0x3f73c)[0]),hex(expected_r11))
  allowed=bytearray(0x40000)
  for start,count in((di,size),(0x3f700,64),(lab('ObjectArtBank')&0x3ffff,4),(0x3fe80,128)):allowed[start:start+count]=b'\1'*count
  if cache_mode:
   for label in('SSZCachedCount','SSZCachedEnd','SSZCacheFirstEnd'):allowed[lab(label)&0x3ffff:(lab(label)&0x3ffff)+4]=b'\1'*4
   ca=lab('SSZCachedSources')&0x3ffff;allowed[ca:ca+8]=b'\1'*8
   assert struct.unpack_from('>II',actual,ca)==(key,dest)and actual[ca+8:ca+512]==bytes(504),'Cache key/source metadata'
   assert struct.unpack_from('>I',actual,lab('SSZCachedCount')&0x3ffff)[0]==1,'Cache count'
   if not hit:
    mi=lab('MirroredObjectSource')&0x3ffff
    for address in(mi,mi+8):allowed[address:address+4]=b'\1'*4
  bad=[j for j,(x,y)in enumerate(zip(before,actual))if x!=y and not allowed[j]];assert not bad,('Decoderownership',case,list(map(hex,bad[:12])))
  reports.append(dict(cache_hit=hit,actual_direct=fast,vector=index,placement=area,wet=wet,bank=object_bank,bytes=size,codec=kind))
 r=dict(passed=True,rom_sha256=hashlib.sha256(n.image).hexdigest(),actual_shared_SH2_cases=len(reports),cache_pose_entry=cache_mode,cache_hit_cases=sum(x['cache_hit']for x in reports),actual_direct_cases=sum(x['actual_direct']for x in reports),palette_vectors=len(vectors),literal_and_run_lengths1_128=True,high_CLUT_colors=True,nibble_order=True,formal_GPR_PR_SP_MACL_MACH=True,SR_T_preserved_finish=True,wet_key_finish=True,odd_area_unaligned_and_source_overlap=True,all_SDRAM_write_canaries=True,codec0_and2_and_otherbank_controls=True,new_BSS=False,scope='Controlled correctness fixture; no NTSC performance claim',cases=reports)
 (R/'32x/generated/test-cttz-palette16-sh2.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps({k:v for k,v in r.items()if k!='cases'}),flush=True)
if __name__=='__main__':
 try:main();sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
