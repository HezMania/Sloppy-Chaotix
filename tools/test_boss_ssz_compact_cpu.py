"""Independent actual68000 SSZ compact producer vs original native expansion.

Mailbox holds gameplay; no new packet reaches the GPU during this CPU proof.
Accepted scratch outputs intentionally differ; all caller-preserved GPRs and
carry/A2 are checked. Fallback compares every output GPR (apart from A5 wrapper
identity) and CCR exactly, plus all768 bytes/count/dirty masks in every case.
"""
import ctypes as C,hashlib,itertools,json,os,struct,subprocess,sys,time,traceback
from pathlib import Path
import test_spring2 as f
R=Path(__file__).resolve().parents[1]
def main():
 raw=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();rows=json.loads((R/'32x/generated/boss-ssz-compounds.json').read_text())['catalogue']
 assert len(rows)==24 and not any(p[2]in(34,38)for r in rows for p in r['mapped']), 'Sliced model requires separately proved metadata counting'
 for r in rows:r.update(enc=3,bank=86)
 old=f.address('CB_QueueCompoundOriginal');actual=f.address('CB_QueueCompound')
 stem=R/f'TEMPfolder/ssz-compact-cpu-{os.getpid()}'
 common=' move.w ($FFFFB900).l,($FFFFF590).w\n move.w ($FFFFB902).l,($FFFF7BF4).l\n lea ($FFFFA800).w,a6\n lea ($FFFFC800).w,a2\n'
 stem.with_suffix('.asm').write_text(' org $95700\n'+common+f' jsr (${actual:X}).l\n rts\n org $95760\n'+common+f' jsr (${old:X}).l\n rts\n')
 q=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert not q.returncode,q.stdout+q.stderr
 blob=stem.with_suffix('.bin').read_bytes();assert len(blob)<=256 and raw[0x95700:0x95700+len(blob)]==b'\xff'*len(blob)
 image=bytearray(raw);image[0x95700:0x95700+len(blob)]=blob;struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
 control=stem.with_suffix('.32x');control.write_bytes(image);os.environ['SPRING_TEST_ROM']=str(control)
 n=f.Native('auto',executor_address=0xa600);c=n.c;lookup=f.address;f.address=lambda k:0x95700 if k=='Compact'else 0x95760 if k=='Original'else lookup(k)
 ram=C.addressof(c.ram)
 def write(a,data):
  b=bytearray(len(data));b[::2]=data[1::2];b[1::2]=data[::2];C.memmove(ram+a,bytes(b),len(b))
 def read(a,size):
  b=C.string_at(ram+a,size);d=bytearray(size);d[::2]=b[1::2];d[1::2]=b[::2];return bytes(d)
 seed=bytes((i*37+19)&255 for i in range(768));source=bytearray((i*7+11)&255 for i in range(64));source[5]=0x80
 nativeptrs=[lookup(x['native_pointer'])for x in rows];assert nativeptrs==sorted(nativeptrs) and len(set(nativeptrs))==24
 cases=accepted=fallbacks=0;started=time.monotonic()
 def exercise(row,count,sx,sy,flip,depth=0x2000,bank=86,alt=0,flag=1,enc=3,pointer=None,mode=1,xy=(0xfff4,0x1234)):
  nonlocal cases,accepted,fallbacks
  data=bytearray(source);struct.pack_into('>I',data,0x10,(mode<<24)|((pointer if pointer is not None else lookup(row['native_pointer']))&0xffffff));data[0x20]=bank;data[0x21]=flip;struct.pack_into('>H',data,8,xy[0]);struct.pack_into('>H',data,12,xy[1]);struct.pack_into('>HH',data,0x3c,sx,sy)
  outputs=[]
  for target in('Original','Compact'):
   write(0xa800,data);write(0xc800,seed);write(0xcfd0,b'\xff'*8 if flag else bytes((1,2,4,8,16,32,64,128)));c.word(0xf594,int(bool(flag)));c.word(0xb900,count);c.word(0xb902,flag);c.byte(0xff8d,enc);c.byte(0x9cb4,alt)
   ram_source=read(pointer&65535,row.get('source_bytes',28))if row.get('dynamic')else None
   regs=n.call(target,d3=depth)
   if ram_source is not None:assert read(pointer&65535,len(ram_source))==ram_source,('Dynamic source RAM mutated',pointer)
   assert read(0xa800,64)==bytes(data),('Actor mutated',row['id'],count)
   for idx in(3,7,8,12,13):assert regs[idx]==n.last_regs[idx],('Formal register',target,idx,row['id'],count)
   assert regs[14]==0xffffa800,('A6',target,regs[14])
   outputs.append(dict(records=read(0xc800,768),count=c.word(0xf590),dirty=c.word(0xf594),pairs=read(0xcfd0,8),regs=regs,ccr=n.sr&31))
  a,b=outputs;assert a['count']==b['count'] and a['dirty']==b['dirty'] and a['pairs']==b['pairs'],('Count/dirty',row['id'],count,sx,sy,a['count'],b['count'])
  scale=(sx or 256,sy or 256);explicit=scale!=(256,256);N=len(row['mapped'])*(2 if explicit else 1)
  expected=enc==row.get('enc',3) and flag and bank==row.get('bank',86) and alt==0 and ((row.get('dynamic_valid',False) and pointer==(0xffff9e84 if row.get('enc')==2 else pointer))if row.get('dynamic')else(pointer is None or pointer==row.get('static_pointer'))) and N>=2 and count+N<=128
  if expected:
   assert b['regs'][10]==0xffffc800,('Accepted incoming A2 restoration',row['id'],count,b['regs'][10])
   assert not(b['ccr']&1),('Accepted carry contract',row['id'],count,b['ccr'])
   accepted+=1;records=bytearray(b['records']);at=count*6;node=struct.unpack_from('>HHH',records,at);draw=struct.unpack_from('>HHH',records,at+6)
   assert node==(scale[0],scale[1],0xc003|(row['id']<<3))and draw==(xy[0],xy[1],0xc4ff|depth|(flip<<8)),('Node',row['id'],node,draw)
   if row.get('dynamic'):
    assert records[at+12:at+12+len(ram_source)]==ram_source,('Inline RAM payload',pointer)
    assert all(struct.unpack_from('>H',records,at+6*i+4)[0]==0 for i in range((12+len(ram_source)+1)//6,N)),('Dynamic tail tags',N)
   else:assert all(struct.unpack_from('>H',records,at+6*i+4)[0]==0 for i in range(2,N)),('Placeholder',row['id'],N)
   expanded=bytearray()
   for dy,dx,model,partflag in row['mapped']:
    if explicit:expanded+=struct.pack('>HHH',*scale,0xc001)
    x=(xy[0]+((-dx if dx<128 else 256-dx)if flip&1 else(dx if dx<128 else dx-256)))&65535
    y=(xy[1]+((-dy if dy<128 else 256-dy)if flip&2 else(dy if dy<128 else dy-256)))&65535
    expanded+=struct.pack('>HHH',x,y,0xc480|depth|(((flip^partflag)&3)<<8)|model)
   assert len(expanded)==N*6
   records[at:at+N*6]=expanded
   assert bytes(records)==a['records'],('Expanded legacy mismatch',row['id'],count,sx,sy,flip)
  else:
   fallbacks+=1;assert a['records']==b['records'],('Fallback bytes',row['id'],count,sx,sy,flip,bank,alt,flag,enc,pointer)
   assert a['regs'][:13]==b['regs'][:13] and a['regs'][14]==b['regs'][14] and a['ccr']==b['ccr'],('Fallback scratch/CCR',row['id'],count,enc,bank,alt,pointer,a['regs'],b['regs'],a['ccr'],b['ccr'])
  cases+=1
 for row in rows:
  for flip,(sx,sy),count in itertools.product(range(4),((0,0),(256,256),(384,128)),range(130)):
   exercise(row,count,sx,sy,flip,depth=0x3800 if count&1 else 0x2000,mode=1+(count&1))
  for flip,(sx,sy),count,xy in itertools.product(range(4),((0,384),(65535,1)),(0,124,125,126,127,128,129),((0,0),(32767,32768),(65535,65535))):
   exercise(row,count,sx,sy,flip,xy=xy)
  print('SSZ progress',row['id'],cases,flush=True)
 row=rows[0];write(0xaa00,bytes((0,0,4,0,0,0,4,128)))
 for bank,alt,flag,enc,pointer,count in itertools.product((0,24,55,86,127),(0,1),(0,1),(0,1,2,3,4,5,6,7),(None,0xffffaa00),(0,124,126,127,128,129)):
  exercise(row,count,384,128,3,bank=bank,alt=alt,flag=flag,enc=enc,pointer=pointer)
 # Valid unrelated ROM lists and malformed mid-tuple pointers must take legacy.
 for pointer,count,flip in itertools.product((lookup('CB_unk_9D21D4'),lookup('CB_unk_8B3464'),lookup(rows[0]['native_pointer'])+1),(0,125,126,127,128,129),range(4)):
  exercise(row,count,256,256,flip,pointer=pointer)
 report=dict(passed=True,rom_sha256=hashlib.sha256(raw).hexdigest(),actual68000_cases=cases,accepted=accepted,fallback=fallbacks,catalogues=24,all768_expanded_bytes=True,count_dirty_pairs_exact=True,actor64B_immutable=True,all_counts0_129=True,all_flips_and_zero_unity_nonunity_scale=True,caller_preserved_GPRs_carry_A2=True,accepted_scratch_deliberately_not_legacy_contract=True,fallback_all_GPR_CCR_exact_except_wrapper_A5=True,mailbox_holds_GPU_publication=True,no_sliced34_model_catalogue=True,NTSC_not_established=True)
 (R/'32x/generated/test-boss-ssz-compact-cpu.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
