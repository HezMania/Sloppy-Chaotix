"""Transition-resident Egg Barrier cockpit, source palettes and polygon kernel."""
import inspect,json,re,struct,subprocess
from pathlib import Path
import build_32x_ssz as ss
from build_32x_cttz import encode_cttz,decode_cttz
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'32x/generated'

def main(serialize_vdp=False):
 source=json.loads((ROOT/'artunc/Egg Barrier/Source.json').read_text())
 source['banks']={'44':source['banks']['44']}
 rom=(ROOT.parent/'chaotix-master/out/chaotix.32x').read_bytes()
 def words(address,n):return list(struct.unpack_from('>'+str(n)+'H',rom,address-(0x880000 if address<0x900000 else 0x700000)))
 base=[sum(((v*31+127)//255)<<shift for v,shift in zip(rgb,(0,5,10)))for rgb in source['palette']]
 palettes=[]
 for hp in range(10):
  for flash in range(2):
   pal=base[:];pal[60:110]=words(0x9D3AF2 if flash else 0x892F92,50)
   pal[111:119]=words(0x9D3972+(max(1,min(8,hp))-1)*16,8)
   palettes.append(pal)
 models=[([(44,i,0,0,0)],256)for i in range(18)]
 text=inspect.getsource(ss.compile_bank)
 text=text.replace('def compile_bank(', 'def compile_egg(')
 a=text.index(' def signature(n):');b=text.index('\n # Source components',a)
 text=text[:a]+' def signature(n):return tuple(0x8000|p[n] for p in palettes)'+text[b:]
 scope=dict(ss.__dict__,encode_stream=encode_cttz,decode_stream=decode_cttz)
 exec(compile(text,'<Egg Barrier palette compiler>','exec'),scope)
 report=scope['compile_egg'](source,palettes,models,{}, {},{},len(models),prefix='egg',symbol='Egg',extra_source_colors=range(111,119),header_bytes=64)
 limits=bytearray(18*4)
 for i,f in enumerate(source['banks']['44']):
  struct.pack_into('>I',limits,i*4,len(limits))
  raw=bytes.fromhex(f['pixels']);w=f['width']
  for y in range(f['height']):
   xs=[x for x in range(w)if raw[y*w+x]]
   limits.extend(struct.pack('>2H',min(xs)if xs else 0,max(xs)+1 if xs else 0))
 (OUT/'egg-row-limits.bin').write_bytes(limits)
 listing=(OUT/'sh2.lst').read_text()
 target=int(re.search(r'^([0-9A-F]+)[^\n]*\bBossPaletteTarget:',listing,re.M)[1],16)
 decode=int(re.search(r'^([0-9A-F]+)[^\n]*\bSSZDecodePose:',listing,re.M)[1],16)
 phase=int(re.search(r'^([0-9A-F]+)[^\n]*\bRingPhase:',listing,re.M)[1],16)
 camera=int(re.search(r'^([0-9A-F]+)[^\n]*\bCameraOffset:',listing,re.M)[1],16)
 nodes=int(re.search(r'^([0-9A-F]+)[^\n]*\bObjectBucketNodes:',listing,re.M)[1],16)
 buckets=int(re.search(r'^([0-9A-F]+)[^\n]*\bObjectBucketHeads:',listing,re.M)[1],16)
 ready=int(re.search(r'^([0-9A-F]+)[^\n]*\bObjectBucketsReady:',listing,re.M)[1],16)
 packed=int(re.search(r'^([0-9A-F]+)[^\n]*\bPackedFrame:',listing,re.M)[1],16)
 frame=int(re.search(r'^([0-9A-F]+)[^\n]*\bObjectFrame:',listing,re.M)[1],16)
 frame_count=int(re.search(r'^([0-9A-F]+)[^\n]*\bObjectFrameCount:',listing,re.M)[1],16)
 models=int(re.search(r'^([0-9A-F]+)[^\n]*\bObjectModels:',listing,re.M)[1],16)
 (OUT/'egg-runtime.asm').write_text(f'BossPaletteTargetAddress: equ ${target+0x20000000:08X}\nEggDecodePoseAddress: equ ${decode:08X}\nEggRingPhaseAddress: equ ${phase+0x20000000:08X}\nEggCameraAddress: equ ${camera+0x20000000:08X}\nEggModelsAddress: equ ${models:08X}\nEggObjectFrameAddress: equ ${frame+0x20000000:08X}\nEggObjectCountAddress: equ ${frame_count+0x20000000:08X}\nEggPackedFrameAddress: equ ${packed+0x20000000:08X}\nEggBucketsAddress: equ ${buckets+0x20000000:08X}\nEggBucketNodesAddress: equ ${nodes+0x20000000:08X}\nEggBucketsReadyAddress: equ ${ready+0x20000000:08X}\nEggMasterMode: equ 0\nEggSerializeVDP: equ {int(serialize_vdp)}\n')
 common=json.loads((OUT/'object-frame-report.json').read_text());pixels=(OUT/'object-pixels.bin').read_bytes();ring=bytearray()
 for pose in range(1,9):
  x,y,primitive,flip=common['models'][str(pose)][0];at,w,h=common['primitives'][primitive]
  rows=[pixels[at+yy*w:at+(yy+1)*w]for yy in range(h)]
  if flip&1:rows=[r[::-1]for r in rows]
  rows=[bytes(8-w//2)+r+bytes(8-w//2)for r in rows]
  for bias in range(4):
   for row in rows:ring.extend(bytes(bias)+row+bytes(4-bias))
 (OUT/'egg-rings.bin').write_bytes(ring)
 result=subprocess.run([str(ROOT/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+','32x/egg-kernel.asm,32x/generated/egg-kernel.bin,,32x/generated/egg-kernel.lst'],cwd=ROOT,capture_output=True)
 if result.returncode:raise RuntimeError((result.stdout+result.stderr).decode(errors='replace'))
 bank=bytearray((OUT/'egg-object-bank.bin').read_bytes()[:report['bank_bytes']])
 offset=len(bank);kernel=(OUT/'egg-kernel.bin').read_bytes();bank.extend(kernel)
 listing=(OUT/'egg-kernel.lst').read_text()
 def entry(name):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+name+':',listing,re.M)[1],16)+offset
 patch=int(re.search(r'^([0-9A-F]+)[^\n]*\bEggBankOffset:',listing,re.M)[1],16)
 struct.pack_into('>I',bank,offset+patch,offset)
 # A separate copy gives each CPU private rasterizer state and mesh scratch.
 runtime=(OUT/'egg-runtime.asm').read_text();(OUT/'egg-runtime.asm').write_text(runtime.replace('EggMasterMode: equ 0','EggMasterMode: equ 1'))
 result=subprocess.run([str(ROOT/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+','32x/egg-kernel.asm,32x/generated/egg-master-kernel.bin,,32x/generated/egg-master-kernel.lst'],cwd=ROOT,capture_output=True)
 (OUT/'egg-runtime.asm').write_text(runtime)
 if result.returncode:raise RuntimeError((result.stdout+result.stderr).decode(errors='replace'))
 master_offset=len(bank);master=bytearray((OUT/'egg-master-kernel.bin').read_bytes());ml=(OUT/'egg-master-kernel.lst').read_text()
 mp=int(re.search(r'^([0-9A-F]+)[^\n]*\bEggBankOffset:',ml,re.M)[1],16);struct.pack_into('>I',master,mp,master_offset)
 special=int(re.search(r'^([0-9A-F]+)[^\n]*\bEggSpecial:',ml,re.M)[1],16)
 patch=int(re.search(r'^([0-9A-F]+)[^\n]*\bEggMasterOffset:',listing,re.M)[1],16)
 struct.pack_into('>I',bank,offset+patch,master_offset+special)
 bank.extend(master)
 color_map=len(bank);bank.extend(bytes(report['source_color_map'][str(i)]for i in range(256)))
 blank=len(bank);bank.extend(bytes(1024));bank.extend(bytes(-len(bank)%4));used=len(bank)
 struct.pack_into('>9I',bank,28,used,entry('EggBankInit'),entry('EggSpecial'),entry('EggPalette'),blank,color_map,entry('EggLZDecode'),entry('EggPaletteLast'),entry('EggClear'))
 (OUT/'egg-object-bank-packed.bin').write_bytes(bank)
 assert used<=64576,used
 bank.extend(bytes(64576-used));(OUT/'egg-object-bank.bin').write_bytes(bank)
 report.update(bank_bytes=used,kernel_offset=offset,kernel_bytes=len(kernel),master_kernel_offset=master_offset,master_kernel_bytes=len(master),ring_template_bytes=len(ring),decoded_cache_bytes=22016+64576-used,normal_first_cache_bytes=22016,palette_shadow_bytes=512,rotation_cache_bytes=6144,palette_states=20,source_palettes=palettes,decode_pose_address=decode,source='Chaotix Obj2_0110, attraction4',rom_address=0x3C0000)
 (OUT/'egg-render-source.json').write_text(json.dumps(report,indent=2)+'\n')
 print('Egg Barrier resident bank:',used,'bytes;',report['colors'],'original RGB555 groups')
 return report

if __name__=='__main__':
 import argparse
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('--serialize-vdp',action='store_true',help='Visual diagnostic only: finish master polygons before slave writes any object pixels')
 main(parser.parse_args().serialize_vdp)



