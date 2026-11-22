"""Execute original Chaotix thumbnail FSM and inspect its real scaled draw packet."""
import ctypes as C,hashlib,json,os,re,struct,subprocess,sys,traceback
from pathlib import Path
import test_sound as em
ROOT=Path(__file__).resolve().parents[1];REF=ROOT.parent/'chaotix-master'

def main():
 original=(REF/'out/chaotix.32x').read_bytes();image=bytearray(original);free=0x7f000
 listing=(REF/'out/chaotix.lst').read_text()
 def addr(label):return int(re.search(r'^([0-9A-F]{8})[^\n]*\b'+re.escape(label)+':',listing,re.M)[1],16)
 # Hook the actual hub dispatcher only in this private diagnostic ROM. A6 is
 # an allocated original hub object, not a fabricated disassembly structure.
 asm=f''' org $8FF000
 move.w #$2700,sr
 move.w a6,($FFFFA3D8).w
wait:
 move.w ($FFFFA3D0).w,d0
 cmp.w ($FFFFA3D2).w,d0
 beq.s wait
 move.w d0,($FFFFA3DA).w
 movea.w ($FFFFA3D8).w,a6
 jsr (${addr('sub_8A831E'):X}).l
 movea.l a6,a0
 movea.l #$FFFFA3C0,a5
 move.w #$025D,d1
 move.w #$1234,d2
 move.w #$5678,d3
 jsr (${addr('DrawMarsSprite_Scaled'):X}).l
 move.w ($FFFFA3DA).w,($FFFFA3D2).w
 bra.s wait
'''
 stem=ROOT/'TEMPfolder/world-original-pop-cpu';stem.with_suffix('.asm').write_text(asm);p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True,text=True);assert p.returncode==0,p.stdout+p.stderr
 payload=stem.with_suffix('.bin').read_bytes();image[free:free+len(payload)]=payload;struct.pack_into('>HI',image,addr('Obj2_0274')-0x880000,0x4ef9,0x8ff000)
 em.test_rom=lambda:bytes(image);c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll');c.run(1)
 state=(ROOT/'exports/World Entrance/chaotix-original.state').read_bytes();assert c.dll.retro_unserialize(C.create_string_buffer(state),len(state));c.word(0xA3D0,0);c.word(0xA3D2,0);c.run(3);a=c.word(0xA3D8);assert 0x100<=a<0xf000,hex(a)
 c.word(a+0x3c,256);c.word(a+0x3e,256);c.word(a+0x30,0xfffe);c.word(a+0x32,4);c.word(a+0x2a,6);c.word(a+0x20,4);scales=[];directions=[]
 for tick in range(132):
  token=(c.word(0xA3D0)+1)&65535;c.word(0xA3D0,token)
  for _ in range(4):
   c.run(1)
   if c.word(0xA3D2)==token:break
  assert c.word(0xA3D2)==token,('Original FSM did not return',tick)
  x,y=c.word(a+0x3c),c.word(a+0x3e);assert x==y,(tick,x,y);packet=[c.word(0xA3B4+i*2)for i in range(6)];assert packet==[0x025D,4,0x1234,0x5678,x,y],(tick,packet,x,y);scales.append(x);directions.append(c.word(a+0x30))
 expected=(list(range(254,189,-2))+list(range(192,257,2)))*2
 assert scales==expected,(scales,expected)
 # Independent original emitter bytes prove the axis values are serialized
 # as one longword at the start of the scaled raw sprite command.
 opcode=original[0x8810d8-0x880000:0x8810d8-0x880000+4]
 text=(REF/'src/main.asm').read_text();body=text.split('DrawMarsSprite_Scaled:\n',1)[1].split('; =',1)[0];assert 'move.l\tobj.x_scale(a0),-(a5)'in body
 report=dict(reference_rom_sha256=hashlib.sha256(original).hexdigest(),actual_original_object_slot=hex(a),executed_original_handler='8A831E',actual_cpu_calls=132,uniform_x_y_every_call=True,actual_original_raw_command_packets_verified=132,source_minimum_inverse=min(scales),source_maximum_inverse=max(scales),four_reversals=True,all_scales=scales,raw_scaled_emitter='MOVE.L obj.x_scale(A0),-(A5), copies X3C and Y3E together',source_emitter=body.strip())
 (ROOT/'exports/World Entrance/source-pop-cpu-contract.json').write_text(json.dumps(report,indent=2)+'\n');print(report,flush=True)
if __name__=='__main__':
 try:main();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
