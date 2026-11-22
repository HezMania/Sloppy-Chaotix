"""Install the existing exact deadline/WDT observation in one live core only."""
import ast,ctypes as C,os,re,struct,subprocess
from pathlib import Path
R=Path(__file__).resolve().parents[1]
def install(core):
 listing=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text()
 def label(name):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+name+':',listing,re.M)[1],16)
 source=ast.parse((R/'tools/probe_boss_frame_deadline.py').read_text())
 predicate=next(n.value for n in ast.walk(source)if isinstance(n,ast.Constant)and isinstance(n.value,str)and n.value.startswith(' org $0603F300\n'))
 camera=f''' org $0603F400
 mov.l #$FFFFFE80,r1
 mov.w #$A527,r0
 mov.w r0,@r1
 mov.l #$FFFFFE81,r1
 mov.b @r1,r0
 extu.b r0,r0
 mov.l #$2603F220,r1
 mov.l r0,@r1
 mov.l #${label('CameraOffset'):X},r1
 mov.l r8,@r1
 mov.l r9,@(4,r1)
 mov.l #${label('PrepareBuffer'):X},r0
 jsr @r0
 nop
 mov.l #${label('ObjectBank')+0x20000000:X},r1
 mov.l #${label('CameraReady')+12:X},r0
 jmp @r0
 nop
 lits
'''
 pieces=[]
 for name,text in [('predicate',predicate),('camera',camera),('predicate-jump',f" org ${label('FrameStillCurrent'):X}\n mov.l #$0603F300,r0\n jmp @r0\n nop\n lits\n"),('camera-jump',f" org ${label('CameraReady'):X}\n mov.l #$0603F400,r0\n jmp @r0\n nop\n lits\n")]:
  stem=R/f'TEMPfolder/shared-motion-profile-{os.getpid()}-{name}';stem.with_suffix('.asm').write_text(text)
  proc=subprocess.run([str(R/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+',str(stem.with_suffix('.asm').relative_to(R))+','+str(stem.with_suffix('.bin').relative_to(R))],cwd=R,capture_output=True);assert proc.returncode==0,proc.stdout+proc.stderr;pieces.append(stem.with_suffix('.bin').read_bytes())
 core.dll.retro_serialize_size.restype=C.c_size_t;size=core.dll.retro_serialize_size();buf=C.create_string_buffer(size)
 def save():assert core.dll.retro_serialize(buf,size);return bytearray(buf.raw)
 raw=save();pos=12
 while pos+5<len(raw):
  kind,n=struct.unpack_from('<BI',raw,pos);pos+=5
  if kind==36:break
  pos+=n
 for address_,blob in((0x3f200,bytes(48)+b'\xff'*4+bytes(44)),(0x3f300,pieces[0]),(0x3f400,pieces[1]),(label('FrameStillCurrent')&0x3ffff,pieces[2]),(label('CameraReady')&0x3ffff,pieces[3])):
  for i,value in enumerate(blob):raw[pos+((address_+i)^1)]=value
 core.dll.retro_unserialize.argtypes=[C.c_void_p,C.c_size_t];core.dll.retro_unserialize.restype=C.c_bool;assert core.dll.retro_unserialize(C.create_string_buffer(bytes(raw)),size)
 def read():
  raw=save();d=raw[pos:pos+n];ram=bytearray(n);ram[::2]=d[1::2];ram[1::2]=d[::2]
  values=struct.unpack_from('>8I',ram,0x3f200);ticks=struct.unpack_from('>5I',ram,0x3f220)
  return dict(diagnostic_only=True,predicate_unchanged=True,counters=dict(zip(('calls','equal_current','consumed_vblank_accepted','consumed_active_rejected','last_frame','last_command','last_vdp_status','different_command_rejected'),values)),ticks=dict(zip(('last_start','last_end','sum','max','min'),ticks)))
 return read
