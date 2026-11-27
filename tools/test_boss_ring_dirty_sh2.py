"""Actual private dirty registration at128 draws; no timing acceptance."""
import ctypes as C,hashlib,json,os,re,struct,subprocess
from pathlib import Path
import test_spring2 as f
from test_cttz_cache_sh2 import chunks,swapped
R=Path(__file__).resolve().parents[1]
def main():
 text=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text()
 def lab(n):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',text,re.M)[1],16)
 n=f.Native('auto',executor_address=0xa600);c=n.c;c.dll.retro_serialize_size.restype=C.c_size_t;length=c.dll.retro_serialize_size();buf=C.create_string_buffer(length);assert c.dll.retro_serialize(buf,length)
 initial=bytes(buf.raw);parts=chunks(initial);off,size=parts[36];base=swapped(initial[off:off+size]);bg=lab('BGTexture')&0x3ffff;rects=lab('ObjectRects')&0x3ffff
 program=f''' org $0603F200
 mov.w #$F0,r0
 ldc r0,sr
 mov.l #$FFFFFE92,r0
 mov #$11,r1
 mov.b r1,@r0
 mov.l #$0603F500,r6
 mov.l #${lab('ObjectCommitted'):X},r0
 mov.l r0,@(4,r6)
 mov.w #128,r0
 mov.l r0,@(8,r6)
Loop:
 mov.l @r6,r0
 and #7,r0
 mov.l #${lab('RingPhase'):X},r1
 mov.l r0,@r1
 mov.l @(4,r6),r1
 mov.w @r1,r0
 exts.w r0,r0
 mov.l r0,@(40,r6)
 mov.w @(2,r1),r0
 exts.w r0,r0
 mov.l r0,@(44,r6)
 mov.w @(4,r1),r0
 mov.l #${lab('BGTexture'):X},r2
 mov.l @(36,r2),r7
 add r2,r7
 mov.l #$24020200,r3
 mov.l #${lab('ObjectRectCounts'):X},r4
 jsr @r7
 nop
 mov.l @r6,r0
 add #1,r0
 mov.l r0,@r6
 mov.l @(4,r6),r0
 add #6,r0
 mov.l r0,@(4,r6)
 mov.l @(8,r6),r0
 add #-1,r0
 mov.l r0,@(8,r6)
 tst r0,r0
 bf Loop
 mov.l #$0603F6E0,r0
 mov #1,r1
 mov.l r1,@r0
Halt:bra Halt
 nop
 lits
'''
 stem=R/f'TEMPfolder/ring-dirty-sh2-{os.getpid()}';stem.with_suffix('.asm').write_text(program)
 p=subprocess.run([str(R/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+',str(stem.with_suffix('.asm').relative_to(R))+','+str(stem.with_suffix('.bin').relative_to(R))+',,'+str(stem.with_suffix('.lst').relative_to(R))],cwd=R,capture_output=True);assert not p.returncode,p.stdout+p.stderr
 code=stem.with_suffix('.bin').read_bytes();assert len(code)<0x300;listing=stem.with_suffix('.lst').read_text();halt=int(re.search(r'^([0-9A-F]+)[^\n]*\bHalt:',listing,re.M)[1],16)
 results=[]
 for name in os.environ.get('BOSS_RING_DIRTY_BANKS','bbz,ssz,aa,cttz,final,kai').split(','):
  symbols=Path(str(n.path.with_suffix(''))+'-symbols');report=json.loads((symbols/f'boss-{name}-render-source.json').read_text());bank_at=f.address('CB_Bank_'+name);used=struct.unpack_from('>I',n.image,bank_at+28)[0];bank=n.image[bank_at:bank_at+used]
  def bbox(model,x,y):
   dx,dy,w,h,*_=report['models'][model];return[x+dx,y+dy,w,h]
  for mixed in (False,True):
   records=[];expected=[];boss=None
   for i in range(128):
    x=10+(i%16)*19;y=10+(i//16)*25;tag=0xc420
    if mixed and i in(0,127):x,y,tag=(160,112,0xc481)if i==0 else(100,100,0xc481)
    records.append((x,y,tag))
    box=bbox(1 if tag==0xc481 else report['ring_first_model']+(i&7),x,y)
    if tag==0xc481:
     if boss is None:boss=box;expected.append(boss)
     else:
      left=min(boss[0],box[0]);top=min(boss[1],box[1]);right=max(boss[0]+boss[2],box[0]+box[2]);bottom=max(boss[1]+boss[3],box[1]+box[3]);boss[:]=[left,top,right-left,bottom-top]
    else:expected.append(box)
   ram=bytearray(base);ram[bg:bg+used]=bank;ram[0x3f200:0x3f200+len(code)]=code;ram[0x3f500:0x3f580]=bytes(128);ram[0x3f6e0:0x3f6e4]=bytes(4)
   struct.pack_into('>I',ram,0x3f500+20,0x06000000+rects)
   source=lab('ObjectCommitted')&0x3ffff;ram[source:source+768]=b''.join(struct.pack('>3H',*v)for v in records)
   for label,value in [('ObjectRectCounts',0),('ObjectWorkerStatus',0),('ObjectBucketsReady',2),('ObjectArtBank',{'bbz':10,'ssz':11,'aa':12,'cttz':13,'final':14,'kai':15}[name]),('SSZCachedCount',0),('SSZCachedEnd',0),('SSZCacheFirstEnd',0),('SSZCacheFirstBase',lab('StageMaskSpace')),('SSZCacheFirstBytes',22016),('SSZCacheTailOffset',used),('SSZCacheCapacity',22016+(72768 if name=='cttz'else 64576)-used)]:struct.pack_into('>I',ram,lab(label)&0x3ffff,value)
   ram[rects:rects+1536+16]=b'\xc3'*(1536+16)
   state=bytearray(initial);state[off:off+size]=swapped(ram)
   for kind,pc,sp in((26,halt,0x0603ff00),(29,0x0603f200,0x0603fb00)):
    at,_=parts[kind];struct.pack_into('<I',state,at+60,sp);struct.pack_into('<I',state,at+64,pc);struct.pack_into('<I',state,at+68,pc);struct.pack_into('<I',state,at+76,0xf0)
   assert c.dll.retro_unserialize(C.create_string_buffer(bytes(state)),len(state));c.run(240);assert c.dll.retro_serialize(buf,length)
   at,amount=chunks(buf.raw)[36];actual=swapped(buf.raw[at:at+amount]);assert struct.unpack_from('>I',actual,0x3f6e0)[0]==1,('Did not complete',name,mixed)
   count=struct.unpack_from('>I',actual,lab('ObjectRectCounts')&0x3ffff)[0];assert count==len(expected),(name,mixed,count,len(expected))
   got=[]
   for i in range(count):
    x,y,wh=struct.unpack_from('>iiI',actual,rects+i*12);got.append([x,y,wh>>16,wh&65535])
   assert got==expected,('Dirty box differs',name,mixed,next((i for i,(a,b)in enumerate(zip(got,expected))if a!=b),None),got[:2],expected[:2])
   assert actual[rects+count*12:rects+1536+16]==b'\xc3'*(1536+16-count*12),('128-slot canary',name,mixed)
   assert struct.unpack_from('>I',actual,0x3f500+20)[0]==0x06000000+rects+count*12
   results.append(dict(bank=name,mixed=mixed,submitted_draw_records=128,dirty_rectangles=count,aligned_clear_bytes=sum((((x+w+3)&~3)-(x&~3))*h for x,y,w,h in got)))
 report=dict(passed=True,rom_sha256=hashlib.sha256(n.image).hexdigest(),cases=results,all128_slots_exact=True,boss_union_unchanged_across_intervening_rings=True,canaries=True,performance_acceptance=False)
 (R/'32x/generated/test-boss-ring-dirty-sh2.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report))
if __name__=='__main__':main()


