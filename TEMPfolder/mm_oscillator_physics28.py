import os,sys,ctypes as C,struct,subprocess,json
from pathlib import Path
sys.path.insert(0,'tools');import test_mm_32x as t
root=Path.cwd();base=root/'TEMPfolder/mm-sorted28';t.ROM=base.with_suffix('.32x');t.LIST=base.with_suffix('.lst');data=t.ROM.read_bytes();osc=t.address('OscillateNumDo');first=data[osc:osc+6];assert first.hex()=='0c380006d005',first.hex()
for kind in('base','skip'):
 code=f''' org $7F000
 move.w d0,-(sp)
 cmpi.b #5,($FFFFFE10).w
 bne.s cont
 cmpi.b #12,($FFFFF600).w
 bne.s cont
 move.w ($FFFFFE04).w,d0
 cmp.w ($FFFFA3F0).w,d0
 bne.s cont
 move.w #1,($FFFFA3F2).w
pause:bra.s pause
cont:
 move.w (sp)+,d0
'''
 if kind=='skip':code+=' cmpi.b #5,($FFFFFE10).w\n beq.s skip\n'
 code+=f' cmpi.b #6,($FFFFD005).w\n jmp (${osc+6:X}).l\n'
 if kind=='skip':code+='skip:rts\n'
 stem=root/f'TEMPfolder/mm-osc-pause-{kind}28';stem.with_suffix('.asm').write_text(code);p=subprocess.run([str(root/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True,text=True);assert not p.returncode,p.stdout+p.stderr
 b=bytearray(data);pay=stem.with_suffix('.bin').read_bytes();b[0x7f000:0x7f000+len(pay)]=pay;struct.pack_into('>HI',b,osc,0x4ef9,0x7f000);struct.pack_into('>H',b,0x18e,sum(struct.unpack('>'+str((len(b)-512)//2)+'H',b[512:]))&65535);stem.with_suffix('.32x').write_bytes(b)
# Snapshot at the identical busy fixture boundary before any measured step.
class Captured(Exception):pass
old=t.RenderState
class Capture:
 def __init__(self,c):
  size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size);assert c.dll.retro_serialize(buf,size);(root/'TEMPfolder/mm-osc-common.state').write_bytes(buf.raw);(root/'TEMPfolder/mm-osc-common.json').write_text(json.dumps(dict(frame=c.word(0xfe04))));raise Captured
if len(sys.argv)==1:
 t.RenderState=Capture
 try:t.busy('auto',0,1,False,30,2)
 except Captured:pass
 print('snapshot saved',flush=True);os._exit(0)
kind=sys.argv[1];import test_sound as em
image=(root/f'TEMPfolder/mm-osc-pause-{kind}28.32x').read_bytes();em.test_rom=lambda:image;c=em.Core(root/'tools/32x/picodrive_libretro.dll',region='auto');state=(root/'TEMPfolder/mm-osc-common.state').read_bytes();assert c.dll.retro_unserialize(C.create_string_buffer(state),len(state));frame=json.loads((root/'TEMPfolder/mm-osc-common.json').read_text())['frame'];c.word(0xa3f0,(frame+60)&65535);c.word(0xa3f2,0)
for n in range(100):
 c.run(1)
 if c.word(0xa3f2):break
assert c.word(0xa3f2)==1,('no native pause',kind,c.word(0xfe04),frame)
(root/f'TEMPfolder/mm-osc-state-{kind}28.bin').write_bytes(bytes(c.byte(a)for a in range(65536)));print(kind,'paused at',c.word(0xfe04),'video',n+1,flush=True);os._exit(0)
