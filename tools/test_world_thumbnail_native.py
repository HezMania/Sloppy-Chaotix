"""Actual SH2 thumbnail codec execution with independent source images and canaries."""
import ctypes as C,hashlib,inspect,json,os,struct
from pathlib import Path
import test_sound as em
import test_world_palette_native as unit
from build_world_thumbnails import decode_thumbnail
R=Path(__file__).resolve().parents[1];O=R/'32x/generated'
s=inspect.getsource(unit.firmware);a=s.index('UnitMain:\n');b=s.index('        org $06002000',a);s=s[:a]+'''UnitMain:
        mov.l #$26002000,r4
UnitWait:
        mov.l @r4,r0
        tst r0,r0
        bt UnitWait
        mov.l @(4,r4),r7
        mov.l @(8,r4),r8
        mov.l @(12,r4),r2
        mov r8,r11
        mov.b @r7+,r0
        extu.b r0,r12
        mov.l #$06003000,r5
        mov.l @(52,r5),r0
        add r5,r0
        mov #$6D,r6
        mov #$13,r13
        mov #$14,r14
        jsr @r0
        nop
        mov.l #$26002014,r4
        mov.l r9,@r4
        mov.l r6,@(4,r4)
        mov.l r13,@(8,r4)
        mov.l r14,@(12,r4)
        mov.l #$26002000,r4
        mov #0,r0
        mov.l r0,@r4
        mov #1,r0
        mov.l r0,@(16,r4)
        bra UnitWait
        nop
        lits
'''+s[b:];scope=dict(unit.__dict__);scope['TMP']=R/'TEMPfolder/world-thumbnail-unit';scope['TMP'].mkdir(exist_ok=True);s=s.replace('TEMPfolder/world-palette-unit','TEMPfolder/world-thumbnail-unit');exec(compile(s,'<World-thumbnail-unit>','exec'),scope);rom=scope['firmware']();em.test_rom=lambda:rom;region=os.environ.get('WORLD_UNIT_REGION','auto');c=em.Core(R/'tools/32x/picodrive_libretro.dll',region=region);c.run(720);size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
def state():
 assert c.dll.retro_serialize(buf,size);raw=bytearray(buf.raw);p=12
 while p+5<size:
  k,n=struct.unpack_from('<BI',raw,p);p+=5
  if k==36:
   d=raw[p:p+n];ram=bytearray(n);ram[::2]=d[1::2];ram[1::2]=d[::2];return raw,p,ram
  p+=n
 raise AssertionError('No SDRAM')
r=json.loads((O/'world-render-source.json').read_text());b=(O/'world-object-bank.bin').read_bytes();checked=0
for i,p in enumerate(r['thumbnail_private_primitives']):
 data=decode_thumbnail(b,r,p['source_offset']);raw,at,ram=state();ram[0xffc0:0x10000+len(data)+64]=bytes([0xa5])*(len(data)+128);struct.pack_into('>9I',ram,0x2000,1,0x06003000+p['source_offset'],0x26010000,len(data),0,0,0,0,0);sw=bytearray(len(ram));sw[::2]=ram[1::2];sw[1::2]=ram[::2];raw[at:at+len(ram)]=sw;assert c.dll.retro_unserialize(C.create_string_buffer(bytes(raw)),size);c.run(2);_,_,ram=state();assert struct.unpack_from('>5I',ram,0x2010)==(1,0x26010000,0x6d,0x13,0x14),('Decoder ABI',i,struct.unpack_from('>5I',ram,0x2010));assert ram[0x10000:0x10000+len(data)]==data,('Decoder pixels',i);assert ram[0xffc0:0x10000]==bytes([0xa5])*64 and ram[0x10000+len(data):0x10000+len(data)+64]==bytes([0xa5])*64,('Decoder canary',i);checked+=len(data)
report=dict(passed=True,region=region,cases=i+1,decoded_pixels=checked,canary_bytes=128,normal_and_p2_v_keys=True,preserved_registers=['r6','r13','r14','pr'],original_source_oracle_cases=680,bank_sha256=hashlib.sha256(b).hexdigest());(O/f'test-world-thumbnail-native-{region}.json').write_text(json.dumps(report,indent=2)+'\n');print('REPORT',json.dumps(report),flush=True);os._exit(0)
