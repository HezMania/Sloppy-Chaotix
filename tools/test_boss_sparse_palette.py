"""Actual68000 sparse palette flush parity against the original full scan."""
import ctypes as C,hashlib,json,os,random,struct,subprocess,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
R=Path(__file__).resolve().parents[1]
def main():
 path=Path(os.environ['ENGINE_TEST_ROM']);image=bytearray(path.read_bytes());stem=R/f'TEMPfolder/palette-sparse-oracle-{os.getpid()}'
 asm=f''' include "Constants.asm"
 include "Variables.asm"
 org $95000
OldFlush:
 movem.l d0-d7/a0-a3,-(sp)
 lea ($FFFF9CA0).w,a0
 moveq #0,d0
 move.b (v_egg_encounter).w,d0
 subq.w #2,d0
 lsl.w #2,d0
 lea (${address('CB_PaletteMasks'):X}).l,a1
 movea.l (a1,d0.w),a1
 moveq #4,d1
Mask:
 move.l (a1)+,d0
 and.l d0,(a0)+
 dbf d1,Mask
 lea ($FFFF9CA0).w,a0
 move.l (a0),d0
 or.l 4(a0),d0
 or.l 8(a0),d0
 or.l 12(a0),d0
 or.l 16(a0),d0
 beq.s Done
 moveq #0,d4
Pending:
 move.w d4,d0
 lsr.w #3,d0
 move.w d4,d1
 andi.w #7,d1
 btst d1,(a0,d0.w)
 beq.s Next
 cmpi.w #128,(v_mars_objectcount).w
 bhs.s Done
 bclr d1,(a0,d0.w)
 move.w d4,d0
 jsr (${address('CB_PaletteAddress'):X}).l
 move.w (a3),d5
 move.w #$C021,d2
 jsr (${address('EB_Record'):X}).l
Next:
 addq.w #1,d4
 cmpi.w #160,d4
 blo.s Pending
Done:
 movem.l (sp)+,d0-d7/a0-a3
 rts
'''
 stem.with_suffix('.asm').write_text(asm);p=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert p.returncode==0,p.stdout+p.stderr
 code=stem.with_suffix('.bin').read_bytes();assert len(code)<512 and image[0x95000:0x95200]==b'\xff'*512;image[0x95000:0x95000+len(code)]=code
 em.test_rom=lambda:bytes(image);c=em.Core(R/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size);c.dll.retro_unserialize.argtypes=[C.c_void_p,C.c_size_t];c.dll.retro_unserialize.restype=C.c_bool
 def save():assert c.dll.retro_serialize(buf,size);return bytearray(buf.raw)
 initial=save();rng=random.Random(0x55532);cases=[]
 def chunks(raw):
  result={};offset=12
  while offset+5<len(raw):
   kind,length=struct.unpack_from('<BI',raw,offset);offset+=5;result[kind]=(offset,length);offset+=length
  return result
 offsets=chunks(initial);ram_at,ram_size=offsets[2];cpu_at=offsets[1][0]
 def native_ram(raw):
  data=raw[ram_at:ram_at+ram_size];ram=bytearray(ram_size);ram[::2]=data[1::2];ram[1::2]=data[::2];return ram
 original_ram=native_ram(initial)
 for encounter in range(2,8):
  for color in range(160):cases.append((encounter,f'one-{color}',1<<color,0))
  for cap in (0,1,64,120,126,127,128):
   for i in range(12):cases.append((encounter,f'random-{cap}-{i}',rng.getrandbits(160),cap))
 rows=[]
 if os.environ.get('BOSS_PALETTE_CASE'):cases=[x for x in cases if x[0]==2 and x[1]==os.environ['BOSS_PALETTE_CASE']]
 for encounter,name,bits,cap in cases:
  palette=bytes(rng.randrange(256)for _ in range(320));poses=bytes(rng.randrange(256)for _ in range(768));outputs=[];times=[]
  for target in (0x95000,address('CB_FlushPalette')):
   raw=bytearray(initial);ram=bytearray(original_ram)
   ram[0xff8d]=encounter;ram[0x9ca0:0x9cb4]=bits.to_bytes(20,'little')
   ram[0x9d00:0x9e00]=palette[:256];ram[0x9cc0:0x9d00]=palette[256:]
   ram[0xc800:0xcb00]=poses;ram[0xcfd0:0xcfd8]=bytes(8)
   struct.pack_into('>H',ram,0xf590,cap);struct.pack_into('>H',ram,0xf594,0)
   # Same caller PC/output area; allregisters are saved after the function.
   # Save CCR without alteringstack: move SR,(abs.w), not a stack pop.
   hook=bytes.fromhex('46FC270033F900C0000800FF7D48')+struct.pack('>HI',0x4eb9,target)+bytes.fromhex('48F9FFFF00FF7D0040F900FF7D4033F900C0000800FF7D4A33FC000100FF7D4460FE')
   ram[0x7c00:0x7c00+len(hook)]=hook;ram[0x7d44:0x7d46]=b'\0\0'
   data=bytearray(ram_size);data[::2]=ram[1::2];data[1::2]=ram[::2];raw[ram_at:ram_at+ram_size]=data
   struct.pack_into('<I',raw,cpu_at+64,0xff7c00);struct.pack_into('<I',raw,cpu_at+68,0x2700)
   assert c.dll.retro_unserialize(C.create_string_buffer(bytes(raw)),size);c.run(1)
   ram=native_ram(save());assert struct.unpack_from('>H',ram,0x7d44)[0]==1
   outputs.append((bytes(ram[0x9ca0:0x9e00]),bytes(ram[0xc800:0xcb00]),bytes(ram[0xcfd0:0xcfd8]),struct.unpack_from('>H',ram,0xf590)[0],struct.unpack_from('>H',ram,0xf594)[0],bytes(ram[0x7d00:0x7d42])))
   times.append(dict(start_HV=hex(struct.unpack_from('>H',ram,0x7d48)[0]),end_HV=hex(struct.unpack_from('>H',ram,0x7d4a)[0])))
  assert outputs[0]==outputs[1],('palette parity',encounter,name,[i for i,(a,b)in enumerate(zip(*outputs))if a!=b],outputs[0][5].hex(),outputs[1][5].hex())
  rows.append(dict(encounter=encounter,case=name,capacity_start=cap,capacity_end=outputs[1][3],old_timing=times[0],new_timing=times[1],passed=True))
 report=dict(rom_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),cases=len(rows),valid_source_indices=160,all_six_banks=len({x['encounter']for x in rows})==6,actual_68000=True,pending_palette_pose_bytes_registers_CCR=True,ascending_order_and_capacity=True,diagnostic_subset=bool(os.environ.get('BOSS_PALETTE_CASE')),passed=True,rows=rows)
 Path(os.environ.get('BOSS_PALETTE_REPORT',str(R/'32x/generated/test-boss-sparse-palette.json'))).write_text(json.dumps(report,indent=2));print({k:v for k,v in report.items()if k!='rows'})
if __name__=='__main__':
 try:main();sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
