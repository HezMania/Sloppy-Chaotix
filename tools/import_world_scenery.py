"""Read-only source import of World Entrance raster and native palette programs."""
import json,struct
from audit_island import ROOT,ROM,addr,ptr,W,L,extract,entry
from import_cttz_scenery import palettes

def raster(section,time):
 table=addr(('off_9BD9DC','off_9BD9DC','off_9BDA18','off_9BDA18','off_9BDA54','off_9BDA54','off_9BDA90')[section]);p=table+struct.unpack_from('>h',ROM,table+time*2)[0];base=addr('off_9BDACC');rows=[]
 for y in range(2):
  group=W(p+y*2);q=base+struct.unpack_from('>h',ROM,base+group)[0];row=[]
  while W(q)<0x8000:
   count,mode,source=struct.unpack_from('>HHI',ROM,q);q+=8
   if not mode:row.extend([254]*count)
   else:
    step={4:8,8:1,20:16}[mode];source=ptr(source)
    for i in range(count):
     target=L(source+i//step*4);assert 0xffffc25e<=target<=0xffffc35a and(target-0xffffc25e)%4==0,(section,time,hex(target),mode,count,i);row.append((target-0xffffc25e)//4)
  assert len(row)==128;rows.extend(row)
 return rows[:256]
def main():
 folder=ROOT/'artunc/World Scenery';folder.mkdir(exist_ok=True);records=[];programs={}
 for t in range(4):
  regional=[]
  for zone in range(5):
   p=addr('off_9BA764')+t*10+zone*2;q=p+struct.unpack_from('>h',ROM,p)[0];regional.append(list(struct.unpack_from('>32H',ROM,q)))
  keys=[]
  for table in('off_9B9EC8','off_9B9E7C','off_9B9F16'):
   pg=palettes(table,0,t);key=f'{table}:{t}';programs[key]=pg;keys.append(key)
  fade=[]
  for table in('off_9B6AAE','off_9B6BE6'):
   p=addr(table)+t*2;q=p+struct.unpack_from('>h',ROM,p)[0];fade.append(list(struct.unpack_from('>32H',ROM,q)))
  records.append(dict(time=t*2,raster=[raster(s,t)for s in range(7)],regional_palettes=regional,programs=keys,light_colors=fade))
 dest=[];p=addr('unk_9B6A6C')
 while W(p)<0x8000:dest.append(W(p));p+=2
 initial=[(-struct.unpack_from('>i',ROM,addr('unk_9BE15A')+i*4)[0])&0xffffffff for i in range(10)]+[0]
 data=dict(source_attraction=7,source_level=0,animation=None,initial_accumulators=initial,records=records,programs=programs,light_destinations=dest)
 (folder/'source.json').write_text(json.dumps(data,separators=(',',':'))+'\n');print('WorldScenery',len(records),'times;programgroups',[len(x)for x in programs.values()],'lightcolors',len(dest))
if __name__=='__main__':main()
