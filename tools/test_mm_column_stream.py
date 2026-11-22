"""Exercise MM column streamer against an independent native name-table oracle."""
import ctypes as C,hashlib,json,os,struct,subprocess,sys,traceback
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import test_sound as em
from test_32x_sonic import address
from native_row_oracle import canonical_rows
ROOT=Path(__file__).resolve().parents[1]
def scenario():
 path=Path(os.environ['MM_TEST_ROM']);raw=path.read_bytes();image=bytearray(raw)
 asm=f''' org $7FE00
 tst.b ($FFFFF5C0).w
 beq.s done
 clr.b ($FFFFF5C0).w
 move.w ($FFFF7100).l,d4
 move.w ($FFFF7102).l,d5
 move.w ($FFFF7104).l,d6
 move.w ($FFFF7106).l,d2
 lea ($FFFF7110).l,a3
 lea ($FFFF0000).l,a4
 moveq #0,d0
 move.w ($FFFF7108).l,d0
 adda.l d0,a4
 jsr (${address('BBZ_StreamTileColumn'):X}).l
 move.b #1,($FFFF710A).l
done:rts
'''
 name='TEMPfolder/mm-column-oracle-hook';(ROOT/(name+'.asm')).write_text(asm);p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',name+'.asm,'+name+'.bin'],cwd=ROOT,capture_output=True);assert not p.returncode,p.stdout
 payload=(ROOT/(name+'.bin')).read_bytes();assert len(payload)<=256;image[0x7fe00:0x7fe00+len(payload)]=payload;struct.pack_into('>I',image,address('VBla_Music')+2,0x7fe00);struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535)
 em.test_rom=lambda:bytes(image);c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll');c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buffer=C.create_string_buffer(size)
 def video():
  assert c.dll.retro_serialize(buffer,size);p=12
  while p+5<size:
   k,n=struct.unpack_from('<BI',buffer.raw,p);p+=5
   if k==3:
    chunk=buffer.raw[p:p+n];return bytes(v for i in range(0,len(chunk),2)for v in(chunk[i+1],chunk[i]))
   p+=n
  assert False
 def long(a):return c.word(a)<<16|c.word(a+2)
 def rl(a):return struct.unpack_from('>I',raw,a)[0]
 def rw(a):return struct.unpack_from('>H',raw,a)[0]
 source_word=canonical_rows(ROOT,"MM",address)
 checked=0;words=0
 for act in range(5):
  c.byte(0xfe30,0);c.word(0xfe10,0x500+act);c.word(0xfe02,1);c.run(480)
  for slot in range(128):
   at=0xd000+slot*74;v=address('TTZ_Return') if slot<32 else 0;c.word(at,v>>16);c.word(at+2,v)
  c.byte(0xf744,1);c.byte(0x9f29,1);c.word(0xf754,0);c.word(0xf756,0);c.run(2)
  rows=rl(address('MM_RowSets')+act*8)
  for plane,header in ((0xc000,(address('v_lvllayout')+8)&65535),(0xe000,(address('v_lvllayout')+10)&65535)):
   for phase in range(32):
    x=[-16,0,16,112,128,240,496,512,1024,4064,4096][phase%11]&65535;y=(phase*80-16)&65535;n=1+phase%16;expected={}
    for block in range(n):
     by=(y&0xfff0)+block*16;bx=x&0xfff0;row=c.word(header+((by>>5)&0x7c));cx=(bx>>7)&255;chunk=c.byte(row+cx) if cx<c.word(header-8) else 0;chunk_pointer=rl(rows+chunk*4);at=((by&0x78)<<2)+((bx&0x70)>>2);dest=plane+((by&0xf0)<<4)+((bx&0x1f0)>>2)
     for off,src in ((0,at),(2,at+2),(128,at+32),(130,at+34)):expected[dest+off]=source_word(chunk_pointer,src)
    before=video();c.word(0x7100,y);c.word(0x7102,x);c.word(0x7104,n-1);c.word(0x7106,plane&0x7fff);c.word(0x7108,header);c.word(0x7110,0);c.word(0x7114,0);c.byte(0x710a,0);c.byte(0xf5c0,1);c.run(1);assert c.byte(0x710a)==1
    after=video()
    for at,v in expected.items():assert struct.unpack_from('>H',after,at)[0]==v,('Columnsourceword',act,phase,hex(at),hex(v),hex(struct.unpack_from('>H',after,at)[0]));words+=1
    for start in(0xc000,0xe000):
     for at in range(start,start+4096,2):
      if at not in expected:assert before[at:at+2]==after[at:at+2],('Outofcolumnwrite',act,phase,hex(at))
    checked+=1
 return dict(rom_sha256=hashlib.sha256(raw).hexdigest(),actual_native_columns=checked,source_words=words,untouched_words_preserved=True,counts_1_to_16=True,all5acts_and_bothplanes=True,wraps_and_blank_edges=True)
if __name__=='__main__':
 try:
  report=scenario();(ROOT/'32x/generated/test-mm-column-oracle.json').write_text(json.dumps(report,indent=2)+'\n');print(report,flush=True);os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
