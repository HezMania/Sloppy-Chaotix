"""Resident original Isolated Island opening objects; no gameplay cart reads."""
import copy,json,re,struct,subprocess,sys
from pathlib import Path
from build_32x_ssz import compile_bank
from build_32x_sonic import tails_art_sources
from export_sonic_sprites import render,palette
import png_indexed
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'32x/generated';REF=ROOT.parent/'chaotix-master'
SCALES=(256,292,341,409,512,682,1024,2048)

def character_indicators(contract):
 source=contract['source'];used={v for bank in ('17','46','47')for f in source['banks'][bank]for v in bytes.fromhex(f['pixels'])}
 free=iter(i for i in range(128,224)if i not in used)
 # Match the permanent actor renderer's floor conversion, then store canonical
 # RGB expansions so the stage allocator's round conversion reproduces it.
 color_slots={}
 def color(rgb):
  rgb5=tuple(v*31//255 for v in rgb)
  if rgb5 not in color_slots:
   slot=next(free);source['palette'][slot]=[v*255//31 for v in rgb5];color_slots[rgb5]=slot
  return color_slots[rgb5]
 def cropped(pixels,width,anchor,colors):
  points=[(i%width,i//width)for i,v in enumerate(pixels)if v];left=min(x for x,y in points);right=max(x for x,y in points)+1;top=min(y for x,y in points);bottom=max(y for x,y in points)+1
  right+=(right-left)&1
  raw=bytes(color(colors[pixels[y*width+x]])if pixels[y*width+x]else 0 for y in range(top,bottom)for x in range(left,right))
  return dict(x=left-anchor,y=top-anchor+(20-(bottom-anchor)),width=right-left,height=bottom-top,pixels=raw.hex())
 w,h,pixels,colors=png_indexed.read(ROOT/'artunc/Players/Sonic32X.png');assert(w,h)==(1024,256)
 sonic=b''.join(pixels[y*w+64:y*w+128]for y in range(64))
 art,maps,scripts,_=tails_art_sources();tail,_,_=render(maps,scripts,art,9,cell=128);body,_,_=render(maps,scripts,art,1,cell=128)
 tails=bytes(b or t for b,t in zip(body,tail));tails_colors=palette(ROOT/'artunc/Players/Sonic and Tails Palette.bin')[0]
 source['banks']['1001']=[cropped(sonic,64,32,colors),cropped(tails,128,64,tails_colors)]

def bake_gate(contract):
 source=contract['source'];frame=source['banks']['46'][17];assert(frame['x'],frame['y'],frame['width'],frame['height'])==(-12,-32,24,64)
 raw=bytes.fromhex(frame['pixels']);images=[]
 for flip in(0,2):
  for scale in SCALES:
   power=scale&(scale-1)==0;c=8192//scale;h=2*c if power else 2*c+1
   bias=(scale-1 if power else 8191-c*scale)if scale!=256 else 0
   axis=[(i*scale+bias)>>8 for i in range(h)]
   if flip:axis=[63-y for y in axis][::-1]
   pixels=b''.join(raw[y*24:(y+1)*24]for y in axis)
   images.append(dict(x=-12,y=0 if flip or power else -1,width=24,height=h,pixels=pixels.hex()))
 source['banks']['1000']=images

def import_source():
 source=json.loads((ROOT/'exports/Isolated Island/sprites.json').read_text());rom=(REF/'out/chaotix.32x').read_bytes()
 def raw(bank,frame):return[[bank,frame,0,0,0]]
 def compound(bank,address):
  at=address-(0x880000 if address<0x900000 else 0x700000);parts=[]
  for n in range(128):
   y,x,frame,flags=struct.unpack_from('>bbBB',rom,at+n*4);parts.append([bank,frame,x,y,flags&7])
   if flags&128:return list(reversed(parts))
  raise ValueError(hex(address))
 models=[];names={}
 def model(name,parts):names['ISL_Frame_'+name]=len(models);models.append((parts,256));return len(models)-1
 model('F4_0',raw(46,13));model('F4_1',raw(46,14));model('FC_0',raw(46,15));model('FC_1',raw(46,16))
 for phase in range(8):model(f'1D8_{phase}',raw(1000,phase))
 model('98_0',raw(46,9));model('98_1',raw(46,8));model('9C_0',compound(47,0x89ae10));model('9C_1',compound(47,0x89ae14))
 frame=source['banks']['47'][13];assert(frame['x'],frame['y'],frame['width'],frame['height'])==(-32,-16,64,32)
 source['banks']['1002']=[];pixels=bytes.fromhex(frame['pixels'])
 # The placed double panel consists of two identical64px originals.
 for piece in range(4):
  x=(piece%2)*32;image=b''.join(pixels[y*64+x:y*64+x+32]for y in range(32));source['banks']['1002'].append(dict(x=-16,y=-16,width=32,height=32,pixels=image.hex()));model(f'9C_Break_{piece}',raw(1002,piece))
 model('100_0',compound(47,0x89b2dc));model('Indicator_0',raw(1001,0));model('Indicator_1',raw(1001,1))
 assert len(models)==23
 names.update(ISL_Frame_1E0_0=2,ISL_Frame_1E0_1=3,ISL_Frame_Indicator_Sonic=21,ISL_Frame_Indicator_Tails=22)
 springs={}
 for kind in range(24):
  ids=[]
  for pose in range(3):
   address=struct.unpack_from('>I',rom,0x2d9c1a+(kind*3+pose)*4)[0];ids.append(len(models));models.append((compound(17,address),256))
  springs[kind]=ids
 assert len(models)==95
 for phase in range(8):models.append((raw(1000,phase+8),256))
 palette_words=list(struct.unpack_from('>32H',rom,0x1c1e))
 result=dict(source=source,palettes=[palette_words]*20,models=models,names=names,scale_tables={},spring_table=springs,public_count=23,runtime=dict(private_v_gate_indices=list(range(95,103)),original_inverse_y_scales=list(SCALES),original_attraction=6,original_sections=list(range(5))))
 character_indicators(result);bake_gate(result)
 path=ROOT/'artunc/Island Chaotix/Source.json';path.parent.mkdir(exist_ok=True);path.write_text(json.dumps(result,separators=(',',':'))+'\n');return result

def main():
 path=ROOT/'artunc/Island Chaotix/Source.json';contract=import_source()if '--import'in sys.argv or not path.exists()else json.loads(path.read_text());contract=copy.deepcopy(contract)
 character_indicators(contract);bake_gate(contract);runtime=contract.pop('runtime')
 from button_art import apply as apply_buttons
 button_bank=apply_buttons(contract,'island')
 report=compile_bank(**contract,external_banks={button_bank},prefix='isl',symbol='ISL',header_bytes=64)
 # Keep assembler lines below its historical255-character limit.
 selectors=OUT/'isl-model-selectors.asm';lines=[]
 for line in selectors.read_text().splitlines():
  if 'dc.b'in line and len(line)>220:
   head,values=line.split('dc.b',1);items=values.strip().split(',')
   for first in range(0,len(items),16):lines.append((head if first==0 else'        ')+'dc.b '+','.join(items[first:first+16]))
  else:lines.append(line)
 selectors.write_text('\n'.join(lines)+'\n')
 with(OUT/'isl-object-ids.asm').open('a')as f:f.write('ISL_Private_VGateBase: equ 95\n')
 result=subprocess.run([str(ROOT/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+','32x/island-kernel.asm,32x/generated/island-kernel.bin,,32x/generated/island-kernel.lst'],cwd=ROOT,capture_output=True)
 if result.returncode:raise RuntimeError((result.stdout+result.stderr).decode(errors='replace'))
 listing=(OUT/'island-kernel.lst').read_text()
 def entry(name):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+name+':',listing,re.M)[1],16)
 bank=bytearray((OUT/'isl-object-bank.bin').read_bytes()[:report['bank_bytes']]);kernel_offset=len(bank);kernel=(OUT/'island-kernel.bin').read_bytes();bank.extend(kernel);bank.extend(bytes((-len(bank))%4));used=len(bank);assert used<=64576
 struct.pack_into('>9I',bank,28,used,kernel_offset+entry('IslandBankInit'),0,0,0,0,0,0,kernel_offset+entry('IslandTransparentRestore'))
 (OUT/'isl-object-bank-packed.bin').write_bytes(bank);bank.extend(bytes(64576-used));(OUT/'isl-object-bank.bin').write_bytes(bank)
 report.update(bank_bytes=used,runtime=runtime,kernel_offset=kernel_offset,kernel_bytes=len(kernel),palette_rows_identical=True,cache_bytes=22528+64576-used,hardware_original='32X',character_indicator_adaptation='Current Sonic and Tails standing poses, footline20; Tails includes idle tail9')
 (OUT/'isl-render-source.json').write_text(json.dumps(report,indent=2)+'\n');(OUT/'isl-bank-layout.asm').write_text(f'ISLPackedBytes: equ {used}\nISLTailCacheBytes: equ {64576-used}\n')
 print('Island original bank:',used,'bytes;',report['colors'],'exact colors; decodedcache',report['cache_bytes']);return report
if __name__=='__main__':main()
