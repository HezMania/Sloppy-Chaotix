"""Fixed CPU pointer ownership for every BBZ scenery animation DMA list.

The 68000 reads these nested tables directly while RV=0; physical cartridge
offsets are valid DMA sources, but are not valid CPU table pointers.
"""
import hashlib,json,os,struct
from pathlib import Path
import test_32x_sonic as m
R=Path(__file__).resolve().parents[1]

def main():
 image=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();rows=[]
 def fixed(pointer,size,context):
  assert 0x880000<=pointer and pointer+size<=0x900000,('Unmapped CPU animation table',context,hex(pointer),size)
  return m.rom_bytes(image,pointer,size)
 roots=struct.unpack('>5I',fixed(m.address('BBZ_AnimationLevels'),20,'level selector'))
 for level,root in enumerate(roots,1):
  groups=struct.unpack('>4I',fixed(root,16,('level root',level)))
  for group,ptr in enumerate(groups):
   count=struct.unpack('>H',fixed(ptr,2,('group',level,group)))[0]
   assert count<=256,('Invalid step count',level,group,count)
   pointer_offset=2+((count+1)&~1)
   frames=struct.unpack('>'+str(count)+'I',fixed(ptr+pointer_offset,count*4,('step pointers',level,group)))
   for step,frame in enumerate(frames):
    runs=struct.unpack('>h',fixed(frame,2,('frame',level,group,step)))[0]
    assert -1<=runs<128,('Invalid DMA list count',level,group,step,runs)
    for run in range(runs+1):
     source,dest,tiles=struct.unpack('>IHH',fixed(frame+2+run*8,8,('DMA tuple',level,group,step,run)))
     physical=source-0x880000 if 0x880000<=source<0x900000 else source&0xffffff
     length=(tiles+1)*32
     assert physical%2==0 and 0<=physical<0x400000 and physical+length<=len(image),('Invalid source span',hex(source),length)
     assert (physical&0x1ffff)+length<=0x20000,('DMA source crosses128KiB page',hex(source),length)
     assert dest+length<=0x10000,('DMA target wraps VRAM',hex(dest),length)
     rows.append(dict(level=level,group=group,step=step,run=run,source=source,bytes=length,destination=dest))
 report=dict(passed=True,rom_sha256=hashlib.sha256(image).hexdigest(),level_roots=len(roots),DMA_tuples=len(rows),all_nested_CPU_tables_fixed=True,all_DMA_spans_even_and_page_bounded=True,rows=rows,scope='Static actual-ROM pointer and span proof; no gameplay or performance claim.')
 (R/'32x/generated/test-rv0-bbz-animation-tables.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items()if k!='rows'}))
if __name__=='__main__':main()
