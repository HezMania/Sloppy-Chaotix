"""Original Amazing Arena sprites in the shared, transition-loaded SDRAM bank."""
import json,re,struct,subprocess,sys
from pathlib import Path
from build_32x_ssz import compile_bank
from build_title_art import png_pixels
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'32x/generated';REF=ROOT.parent/'chaotix-master'
COUNTS={'008':1,'140':5,'178':1,'01C':1,'034':2,'038':3,'03C':1,'044':1,'050':9,'04C':1,'174':1,'280':4,'284':2,'28C':8,'290':3,'2F0':8,'2F4':8,'148':2,'14C':2,'150':2,'154':2,'23C':2,'240':2,'244':2,'248':2,'004':1,'00C':1,'000':1,'24C':1}

def import_source():
 source=json.loads((ROOT/'exports/Amazing Arena/sprites.json').read_text())
 asm=(REF/'src/main.asm').read_text();rom=(REF/'out/chaotix.32x').read_bytes()
 def body(label):return asm.split('\n'+label+':',1)[1]
 def words(label):
  values=[]
  for line in body(label).splitlines():
   m=re.match(r'\s*dc.w\s+(.+)',line)
   if m:values.extend(int(v.strip().replace('$','0x'),0) for v in m[1].split(','))
   if len(values)>=32:return values[:32]
  raise ValueError(label)
 palettes=[]
 for act in range(1,6):
  labels=re.findall(r'^\s*dc.l\s+(\w+)',body(f'AmazingArena{act}MarsPals'),re.M)[:4]
  for label in labels:
   target=re.search(r'^\s*dc.l\s+(\w+)',body(label),re.M)[1];palettes.append(words(target))
 def compound(bank,address):
  offset=address-(0x880000 if address<0x900000 else 0x700000);parts=[]
  for n in range(128):
   y,x,frame,flags=struct.unpack_from('>bbBB',rom,offset+n*4);parts.append((bank,frame,x,y,flags&3))
   if flags&128:return parts
  raise ValueError(hex(address))
 names={};models=[]
 for kind,count in COUNTS.items():
  for pose in range(count):names[f'AA_Frame_{kind}_{pose}']=len(models);models.append(([],256))
 def model(kind,pose,parts,scale=256):models[names[f'AA_Frame_{kind}_{pose}']]=(parts,scale)
 def raw(bank,frame):return [(bank,frame,0,0,0)]
 # RAW source sprites encode BANK in oSprite.low, FRAME in var20.high.
 # Compound sprites instead encode BANK in var20.high and FRAME per piece.
 model('008',0,raw(41,20))
 model('140',0,compound(41,0x9d91b8));model('178',0,compound(41,0x89d0d0));model('01C',0,compound(41,0x89e1f8))
 for i,a in enumerate((0x9d982a,0x9d9832)):model('034',i,compound(60,a))
 for i,a in enumerate((0x9d983a,0x9d983e,0x9d9842)):model('038',i,compound(61,a))
 model('03C',0,compound(60,0x9d9846));model('044',0,compound(41,0x89d9a6))
 for i in range(9):model('050',i,compound(41,0x89d932+i*12))
 model('04C',0,compound(41,0x89d99e));model('174',0,compound(18,0x89d60c))
 for i,a in enumerate((0x9d9896,0x9d989e,0x9d98a6,0x9d98ae)):model('280',i,compound(72,a))
 for i,a in enumerate((0x8a0824,0x8a082c)):model('284',i,compound(72,a))
 # Native children retain both dynamic endpoint coordinates exactly. Only the
 # body belongs to this pose; its detached tip has a separate original frame.
 for facing in range(2):
  for pose in range(4):model('28C',facing*4+pose,compound(54,0x9d3224+facing*8)[:1])
 for i,a in enumerate((0x8b5e8e,0x8b5e96,0x8b5e9e)):model('290',i,compound(54,a))
 scales=(0x100,0x124,0x155,0x199,0x200,0x2aa,0x400,0x800)
 for kind,address in (('2F0',0x9d9308),('2F4',0x9d9318)):
  for pose,scale in enumerate(scales):model(kind,pose,compound(41,address),scale)
 for kind,bank,first,flags in (('148',36,21,0),('14C',36,21,2),('150',36,23,0),('154',36,23,1),
                               ('23C',41,14,0),('240',41,14,2),('244',41,16,0),('248',41,16,1)):
  for pose in range(2):model(kind,pose,[(bank,first+pose,0,0,flags)])
 # Preserve original texture pixels and exact 32px fragment anchors.
 parent={}
 for b,f,dx,dy,flags in models[names['AA_Frame_140_0']][0]:
  image=source['banks'][str(b)][f];w=image['width']
  for n,value in enumerate(bytes.fromhex(image['pixels'])):
   if not value:continue
   x=image['x']+n%w;y=image['y']+n//w
   if flags&1:x=-x-1
   if flags&2:y=-y-1
   parent[dx+x,dy+y]=value
 virtual=[]
 for i in range(4):
  pixels=bytes(parent.get((-64+i*32+x,-16+y),0) for y in range(32) for x in range(32))
  virtual.append(dict(x=-16,y=-16,width=32,height=32,pixels=pixels.hex()));model('140',i+1,raw(1000,i))
 source['banks']['1000']=virtual
 names['AA_Frame_28C_Tip']=len(models);models.append((raw(54,1),256))
 # The new reward has no S1 equivalent. Keep the supplied common monitor body,
 # adding the original Chaotix shrink icon without fitting it to native CRAM.
 _,_,sheet=png_pixels(ROOT/'artunc/Objects32X/Monitors.png',alpha=True)
 used={v for parts,_ in models for b,f,*_ in parts for v in bytes.fromhex(source['banks'][str(b)][f]['pixels'])}
 def color555(p):return sum(((v*31+127)//255)<<shift for v,shift in zip(p,(0,5,10)))
 fixed={color555(p):i for i,p in enumerate(source['palette']) if i and (i&127)<96}
 free=iter(i for i in range(128,224) if i not in used);pixels=[]
 for row in sheet[:32]:
  for r,g,b,a in row[:32]:
   if not a:pixels.append(0);continue
   key=color555((r,g,b))
   if key not in fixed:
    slot=next(free);source['palette'][slot]=[r,g,b];fixed[key]=slot
   pixels.append(fixed[key])
 source['banks']['1002']=[dict(x=-16,y=-17,width=32,height=32,pixels=bytes(pixels).hex())]
 names['AA_Frame_ShrinkIcon']=len(models);models.append(([(18,15,0,-4,0)],256))
 names['AA_Frame_ShrinkMonitor']=len(models);models.append(([(1002,0,0,0,0),(18,15,0,-4,0)],256))
 public_count=len(models);springs={}
 for kind in (0,2,3,8):
  ids=[]
  for pose in range(3):
   address=struct.unpack_from('>I',rom,0x2d9c1a+(kind*3+pose)*4)[0];ids.append(len(models));models.append((compound(17,address),256))
  springs[kind]=ids
 contract=dict(source=source,palettes=palettes,models=models,names=names,scale_tables={},spring_table=springs,public_count=public_count,
  runtime=dict(sine=rom[0x7575c:0x7595c].hex(),mesh_vertices=[[[0,-34],[4,0],[0,5],[-4,0]],[[0,-34],[2,-29],[2,-2],[-2,-2],[-2,-29]],[[0,-25],[4,-14],[0,-2],[-4,-14]]]))
 target=ROOT/'artunc/AA Chaotix/Source.json';target.parent.mkdir(exist_ok=True);target.write_text(json.dumps(contract,separators=(',',':'))+'\n')
 return contract

def main():
 target=ROOT/'artunc/AA Chaotix/Source.json'
 contract=import_source() if '--import' in sys.argv or not target.exists() else json.loads(target.read_text())
 runtime=contract.pop('runtime')
 from button_art import apply as apply_buttons
 button_bank=apply_buttons(contract,'aa')
 report=compile_bank(**contract,external_banks={button_bank},prefix='aa',symbol='AA',extra_source_colors=(*range(96,128),62),header_bytes=64)
 (OUT/'aa-original-sine.bin').write_bytes(bytes.fromhex(runtime['sine']))
 result=subprocess.run([str(ROOT/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+',
  '32x/aa-mesh-kernel.asm,32x/generated/aa-mesh-kernel.bin,,32x/generated/aa-mesh-kernel.lst'],cwd=ROOT,capture_output=True)
 if result.returncode:raise RuntimeError((result.stdout+result.stderr).decode(errors='replace'))
 bank=bytearray((OUT/'aa-object-bank.bin').read_bytes()[:report['bank_bytes']])
 kernel_offset=len(bank);kernel=(OUT/'aa-mesh-kernel.bin').read_bytes();bank.extend(kernel)
 colors_offset=len(bank);bank.extend(bytes(report['source_color_map'][str(i)] for i in (105,96,96)));bank.extend(bytes((-len(bank))%4))
 arch_offset=len(bank);arch=contract['source']['banks']['41'][20];pixels=bytes.fromhex(arch['pixels']);assert (arch['width'],arch['height'])==(128,64)
 bank.extend(sum((1<<(7-bit)) if pixels[y*128+x+bit] else 0 for bit in range(8)) for y in range(64) for x in range(0,128,8))
 used=len(bank);assert used<=64576,('AA resident bank exceeds SDRAM ownership',used)
 struct.pack_into('>5I',bank,28,used,kernel_offset,colors_offset,report['source_color_map']['62'],arch_offset)
 bank.extend(bytes(64576-used));(OUT/'aa-object-bank.bin').write_bytes(bank)
 report.update(bank_bytes=used,kernel_offset=kernel_offset,kernel_bytes=len(kernel),mesh_color_offset=colors_offset,
  arch_mask_offset=arch_offset,mesh_vertices=runtime['mesh_vertices'],mesh_sine=runtime['sine'])
 (OUT/'aa-render-source.json').write_text(json.dumps(report,indent=2)+'\n')
 (OUT/'aa-bank-layout.asm').write_text(f'AAPackedBytes: equ {used}\nAATailCacheBytes: equ {64576-used}\n')
 print('AA bank with resident PIC mesh kernel:',used,'bytes; pose cache',22528+64576-used,'bytes')
 return report
if __name__=='__main__':main()
