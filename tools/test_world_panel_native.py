"""Execute World transparent panel clipping against actual SH2 framebuffer RAM."""
import ctypes as C,hashlib,inspect,json,os,struct
from pathlib import Path
import test_sound as em
import test_world_palette_native as unit
R=Path(__file__).resolve().parents[1];O=R/'32x/generated';s=inspect.getsource(unit.firmware);a=s.index('UnitMain:\n');b=s.index('        org $06002000',a);s=s[:a]+'''UnitMain:
        mov.l #$26002000,r7
UnitWait:
        mov.l @r7,r0
        tst r0,r0
        bt UnitWait
        mov.l #$24000200,r1
        mov.l #$5A5A5A5A,r0
        mov.w #30720,r2
UnitSeedFramebuffer:
        mov.l r0,@r1
        add #4,r1
        dt r2
        bf UnitSeedFramebuffer
        mov.l #$26002000,r7
        mov.l @(4,r7),r0
        mov.l #$06003000,r2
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
'''+s[b:];scope=dict(unit.__dict__);scope['TMP']=R/'TEMPfolder/world-panel-unit';scope['TMP'].mkdir(exist_ok=True);s=s.replace('TEMPfolder/world-palette-unit','TEMPfolder/world-panel-unit');exec(compile(s,'<World-panel-unit>','exec'),scope);rom=scope['firmware']();em.test_rom=lambda:rom;region=os.environ.get('WORLD_UNIT_REGION','auto');c=em.Core(R/'tools/32x/picodrive_libretro.dll',region=region);c.run(720);size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
def state():
 assert c.dll.retro_serialize(buf,size);raw=bytearray(buf.raw);p=12;ch={}
 while p+5<size:
  k,n=struct.unpack_from('<BI',raw,p);p+=5;ch[k]=(p,raw[p:p+n]);p+=n
 at,d=ch[36];ram=bytearray(len(d));ram[::2]=d[1::2];ram[1::2]=d[::2];d=ch[37][1];fb=bytearray(len(d));fb[::2]=d[1::2];fb[1::2]=d[::2];return raw,at,ram,fb
r=json.loads((O/'world-render-source.json').read_text());cases=[];checked=0
for width in(32,48,320):
 for flip in range(4):
  for x,y in((100,112),(3,112),(1,112),(-16,112),(312,112),(319,112),(0,0),(0,223),(-40,-40),(330,300),(160,-120),(160,350)):
   raw,at,ram,_=state();struct.pack_into('>4I',ram,0x2000,1,172 if width==320 else 170+(width==48),0,0);struct.pack_into('>I',ram,0x211c,flip);struct.pack_into('>2i',ram,0x2128,x,y);sw=bytearray(len(ram));sw[::2]=ram[1::2];sw[1::2]=ram[::2];raw[at:at+len(ram)]=sw;assert c.dll.retro_unserialize(C.create_string_buffer(bytes(raw)),size);c.run(4);_,_,ram,fb=state();done=struct.unpack_from('>I',ram,0x2008)[0];assert done==1,('Paneldidnotreturn',width,flip,x,y);model=struct.unpack_from('>I',ram,0x200c)[0];assert model==0x06003000+(r['flash_model']if width==320 else r['panel_clear_models'][width==48])
   left=0 if width==320 else x-width if flip&1 else x;top=0 if width==320 else y-112;expected=bytearray(bytes([0x5a])*(240*512))
   for yy in range(max(0,top),min(224,top+224)):
    for xx in range(max(0,left),min(320,left+width)):expected[yy*512+xx]=r['flash_pattern']&255 if width==320 else 0
   planes=[fb[base+512:base+512+240*512]for base in(0,131072)];assert expected in planes,('Panelrectsource',width,flip,x,y,[(sum(a!=b for a,b in zip(p,expected)))for p in planes]);checked+=len(expected);cases.append([width,flip,x,y])
report=dict(passed=True,region=region,cases=len(cases),framebuffer_bytes_checked=checked,source_semantics='Source mode0 transparent clear and mode5 palette-index5 fullscreen fill; outside pixels preserved',all_x_mod4_and_edges=True,normal_not_overwrite_address=True,dummy_model_preserves_dirty_rectangle_contract=True,bank_sha256=hashlib.sha256((O/'world-object-bank.bin').read_bytes()).hexdigest());(O/f'test-world-panel-native-{region}.json').write_text(json.dumps(report,indent=2)+'\n');print('REPORT',json.dumps(report),flush=True);os._exit(0)
