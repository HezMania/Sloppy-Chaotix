"""Execute exact World UV sampling over nonzero and partially transparent pixels."""
import ctypes as C,hashlib,inspect,json,os,struct
from pathlib import Path
import test_sound as em
import test_world_palette_native as unit
R=Path(__file__).resolve().parents[1];T=Path(os.environ.get('WORLD_BANK_DIR',str(R/'32x/generated')));O=R/'32x/generated';s=inspect.getsource(unit.firmware);a=s.index('UnitMain:\n');b=s.index('        org $06002000',a);s=s[:a]+'''UnitMain:
        mov.l #$26002000,r7
UnitWait:
        mov.l @r7,r0
        tst r0,r0
        bt UnitWait
        mov.l #$24000200,r1
        mov.l #$5A5A5A5A,r0
        mov.w #30720,r2
UnitSeed:
        mov.l r0,@r1
        add #4,r1
        dt r2
        bf UnitSeed
        mov.l #$26002000,r7
        mov.l @(4,r7),r0
        mov.l #$26003000,r2
        mov.l @(36,r2),r1
        add r2,r1
        mov.l #$24020200,r3
        mov.l #$26002100,r6
        jsr @r1
        nop
        mov.l #$26002000,r7
        mov.l r1,@(12,r7)
        mov #0,r0
        mov.l r0,@r7
        mov #1,r0
        mov.l r0,@(8,r7)
        bra UnitWait
        nop
        lits
'''+s[b:];s=s.replace('32x/generated/world-object-bank-packed.bin',(T/'world-object-bank-packed.bin').relative_to(R).as_posix()).replace('TEMPfolder/world-palette-unit','TEMPfolder/world-direct-alpha-unit');scope=dict(unit.__dict__);scope['TMP']=R/'TEMPfolder/world-direct-alpha-unit';scope['TMP'].mkdir(exist_ok=True);exec(compile(s,'<World-direct-alpha-unit>','exec'),scope);rom=scope['firmware']();em.test_rom=lambda:rom;region=os.environ.get('WORLD_UNIT_REGION','auto');c=em.Core(R/'tools/32x/picodrive_libretro.dll',region=region);c.run(720);size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
def state():
 assert c.dll.retro_serialize(buf,size);raw=bytearray(buf.raw);p=12;ch={}
 while p+5<size:
  k,n=struct.unpack_from('<BI',raw,p);p+=5;ch[k]=(p,raw[p:p+n]);p+=n
 at,d=ch[36];ram=bytearray(len(d));ram[::2]=d[1::2];ram[1::2]=d[::2];d=ch[37][1];fb=bytearray(len(d));fb[::2]=d[1::2];fb[1::2]=d[::2];return raw,at,ram,fb
r=json.loads((T/'world-render-source.json').read_text());mapping={int(k):v for k,v in r['source_color_map'].items()};refs=json.loads((R/'exports/World Entrance/thumbnail-original-scales-flips.json').read_text())['records'];checked=alpha=cases=0
for f in refs + [dict(f, synthetic_alpha=True) for f in refs if f['inverse'] in (190,222,254)]:
 positions=[(160,112)]
 if f['inverse']in(190,222,254):positions += [(0,112),(319,112),(160,0),(160,223),(0,0),(319,223),(161,112)]
 for x,y in positions:
  raw,at,ram,_=state();
  synthetic=f.get('synthetic_alpha',False)
  if synthetic:
   for offset in r['thumbnail_raw_offsets']:
    for j in range(2880):
     if ram[0x3000+offset+j] & 1:ram[0x3000+offset+j]=0
  else:
   bank=(T/'world-object-bank.bin').read_bytes()
   for offset in r['thumbnail_raw_offsets']:ram[0x3000+offset:0x3000+offset+2880]=bank[offset:offset+2880]
  index=f['attraction']*34+(f['inverse']-190)//2;struct.pack_into('>4I',ram,0x2000,1,index,0,0);struct.pack_into('>I',ram,0x211c,f['flip']);struct.pack_into('>2i',ram,0x2128,x,y);sw=bytearray(len(ram));sw[::2]=ram[1::2];sw[1::2]=ram[::2];raw[at:at+len(ram)]=sw;assert c.dll.retro_unserialize(C.create_string_buffer(bytes(raw)),size);c.run(4);_,_,ram,fb=state();assert struct.unpack_from('>I',ram,0x2008)[0]==1
  expected=bytearray(bytes([0x5a])*(240*512))
  for i,v in enumerate(bytes.fromhex(f['pixels'])):
   xx=x+f['x']+i%f['width'];yy=y+f['y']+i//f['width']
   if 0<=xx<320 and 0<=yy<224:
    if v and not(synthetic and mapping[v]&1):expected[yy*512+xx]=mapping[v]
    else:alpha+=1
  planes=[fb[base+512:base+512+240*512]for base in(0,131072)];assert expected in planes,('Originaldirectalpha',f['attraction'],f['inverse'],f['flip'],x,y,[sum(a!=b for a,b in zip(p,expected))for p in planes]);checked+=len(expected);cases+=1
result=dict(passed=True,region=region,cases=cases,framebuffer_bytes_checked=checked,original_five_images_all34scales_all4flips=True,mutable_test_textures_read_uncached=True,transparent_pixels_preserve_nonzero_background=alpha,all_edges_corners_and_odd_x=True,bank_sha256=hashlib.sha256((T/'world-object-bank.bin').read_bytes()).hexdigest());(T/f'test-world-direct-alpha-{region}.json').write_text(json.dumps(result,indent=2)+'\n');print('REPORT',json.dumps(result),flush=True);os._exit(0)
