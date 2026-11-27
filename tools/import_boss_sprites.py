"""Decode boss sprite banks using Chaotix's own SH2 loader in a reference snapshot.
Only an in-memory reference instance is altered. Reference source/ROM stay read-only.
"""
import ctypes as C,json,re,struct,subprocess,sys
from pathlib import Path
import test_sound as em
from export_chaotix_objects import extract
ROOT=Path(__file__).resolve().parents[1];REF=ROOT.parent/'chaotix-master';OUT=ROOT/'exports/Chaotix Bosses'
# Selector retail list unk_20A04CD loads Metal bank4B at60 and bank5A at3C.
# Kai later rebinds bank4B to3C; its separate snapshot handles that state.
RESOURCES={'bbz':[(0x18,0x3c),(0x6a,1)],'ssz':[(0x56,0x3c),(0x57,1)],'aa':[(0x36,0x3c),(0x49,0x60)],'cttz':[(0x37,0x3c),(0x38,0x60)],'final':[(0x4b,0x60),(0x5a,0x3c),(0x19,1)],'kai':[(0x4b,0x3c),(0x6b,0xbd),(0x71,0x3c)]}
def main(name):
 OUT.mkdir(exist_ok=True,parents=True)
 if name=='kai':
  # Kai rebinds its combined bank113 during the retail encounter. Decode the
  # actual loaded resource state rather than guessing loader palette bases.
  state=ROOT/'TEMPfolder/reference-kai-entry.state'
  data=extract(state.read_bytes(),REF,(75,107,113,28))
  data['banks']['28']=data['banks']['28'][:8]
  (OUT/(name+'-sprites.json')).write_text(json.dumps(data,separators=(',',':'))+'\n')
  print('kai: exact retail encounter snapshot, particle frames0..7')
  return
 listing=(REF/'out/chaotix.lst').read_text(errors='replace')
 def addr(label):return int(re.search(r'^([0-9A-F]{8})[^\n]*\b'+label+':',listing,re.M)[1],16)
 stem=OUT/(name+'-loader')
 stem.with_suffix('.asm').write_text(f" org $FFFFA300\n move.w #$D45E,($FFFFD01E).w\n lea ($FFFFA380).w,a0\n jsr (${addr('sub_882EF8'):X}).l\n jsr (${addr('QueueMarsDrawCmds'):X}).l\n move.w #2,($A15120).l\nwait: tst.w ($A15120).l\n bne.s wait\n move.w #$B055,($FFFFA3F0).w\ndone: bra.s done\n")
 result=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True)
 if result.returncode:raise RuntimeError(result.stdout+result.stderr)
 em.test_rom=lambda:(REF/'out/chaotix.32x').read_bytes()
 core=em.Core(ROOT/'tools/32x/picodrive_libretro.dll');core.run(1)
 state=(ROOT/'32x/generated/chaotix-original.state').read_bytes()
 core.dll.retro_serialize_size.restype=C.c_size_t;size=core.dll.retro_serialize_size()
 if len(state)!=size:raise ValueError(('Snapshot size',len(state),size))
 core.dll.retro_unserialize(C.create_string_buffer(state),size)
 for i,v in enumerate(stem.with_suffix('.bin').read_bytes()):core.byte(0xa300+i,v)
 resources=RESOURCES[name]
 for i,v in enumerate(bytes(x for pair in resources for x in pair)+b'\xff\x00'):core.byte(0xa380+i,v)
 core.word(0xa3f0,0)
 buff=C.create_string_buffer(size);core.dll.retro_serialize(buff,size);state=bytearray(buff.raw)
 struct.pack_into('<I',state,81,0xffffa300);struct.pack_into('<I',state,85,0x2300)
 core.dll.retro_unserialize(C.create_string_buffer(bytes(state)),size);core.run(120)
 core.dll.retro_serialize(buff,size)
 (OUT/(name+'-decoded.state')).write_bytes(buff.raw)
 if core.word(0xa3f0)!=0xb055:raise ValueError(('Loader did not complete',name,hex(core.word(0xa3f0))))
 data=extract(buff.raw,REF,tuple(b for b,_ in resources))
 (OUT/(name+'-sprites.json')).write_text(json.dumps(data,separators=(',',':'))+'\n')
 print(name,[(k,len(v),sum(len(bytes.fromhex(f['pixels']))for f in v))for k,v in data['banks'].items()])
if __name__=='__main__':
 try:main(sys.argv[1]);sys.stdout.flush();__import__('os')._exit(0)
 except:__import__('traceback').print_exc();sys.stderr.flush();__import__('os')._exit(1)
