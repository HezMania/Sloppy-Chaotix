"""Execute all16 original cabinet-body color phases on the resident SH2 PIC."""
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
        mov.l @(12,r7),r0
        tst r0,r0
        bt UnitNoReset
        mov.l #$20004200,r2
        mov.w #256,r3
        mov.w #$1000,r0
UnitSeed:
        mov.w r0,@r2
        add #2,r2
        add #1,r0
        dt r3
        bf UnitSeed
        mov.l #$06003000,r1
        mov.l @(32,r1),r0
        add r1,r0
        jsr @r0
        nop
UnitNoReset:
        mov.l #$26002000,r7
        mov.l @(4,r7),r0
        mov.w #174,r1
        add r1,r0
        mov.l #$06003000,r2
        mov.l @(36,r2),r7
        add r2,r7
        jsr @r7
        nop
        mov.l #$26002000,r7
        mov.l r1,@(16,r7)
        mov #0,r0
        mov.l r0,@r7
        mov #1,r0
        mov.l r0,@(8,r7)
        bra UnitWait
        nop
        lits
'''+s[b:];scope=dict(unit.__dict__);scope['TMP']=R/'TEMPfolder/world-body-palette-unit';scope['TMP'].mkdir(exist_ok=True);s=s.replace('TEMPfolder/world-palette-unit','TEMPfolder/world-body-palette-unit');exec(compile(s,'<World-body-unit>','exec'),scope);rom=scope['firmware']();em.test_rom=lambda:rom;region=os.environ.get('WORLD_UNIT_REGION','auto');c=em.Core(R/'tools/32x/picodrive_libretro.dll',region=region);c.run(720);size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
def state():
 assert c.dll.retro_serialize(buf,size);raw=bytearray(buf.raw);p=12;ch={}
 while p+5<size:
  k,n=struct.unpack_from('<BI',raw,p);p+=5;ch[k]=(p,raw[p:p+n]);p+=n
 at,d=ch[36];ram=bytearray(len(d));ram[::2]=d[1::2];ram[1::2]=d[::2];return raw,at,ram,struct.unpack('<256H',ch[38][1])
r=json.loads((O/'world-render-source.json').read_text());mapping={int(k):v for k,v in r['source_color_map'].items()};palette=[0x1000+i for i in range(256)];groups=r['body_animation_groups'];phases=list(range(16))+[15,0,0,8,3];checked=0
for number,phase in enumerate(phases):
 raw,at,ram,_=state();struct.pack_into('>5I',ram,0x2000,1,phase,0,number==0,0);sw=bytearray(len(ram));sw[::2]=ram[1::2];sw[1::2]=ram[::2];raw[at:at+len(ram)]=sw;assert c.dll.retro_unserialize(C.create_string_buffer(bytes(raw)),size);c.run(2);_,_,ram,actual=state();assert struct.unpack_from('>I',ram,0x2008)[0]==1
 for group in groups:palette[mapping[group['destination']]]=group['frames'][phase][0]^0x8000
 assert list(actual)==palette,('Bodypalette',phase,[(i,a,b)for i,(a,b)in enumerate(zip(actual,palette))if a!=b]);checked+=256
result=dict(passed=True,region=region,cases=len(phases),hardware_palette_word_checks=checked,source_groups=[108,109,110],original_sixteen_phases=True,repeated_phase_no_leak=True,protected_nonbody_colors=True,bank_sha256=hashlib.sha256((O/'world-object-bank.bin').read_bytes()).hexdigest());(O/f'test-world-body-palette-native-{region}.json').write_text(json.dumps(result,indent=2)+'\n');print('REPORT',json.dumps(result),flush=True);os._exit(0)
