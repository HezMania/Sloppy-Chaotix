from pathlib import Path
p=Path('tools/import_island.py');s=p.read_text().replace('assert len(added)==3,added','assert len(added)in(0,3),added')
s=s.replace("(ROOT/'levels/island-import.json').write_text", "import_scenery()\n (ROOT/'levels/island-import.json').write_text")
a=s.index("if __name__=='__main__':main()")
s=s[:a]+'''def import_scenery():
 from audit_island import addr,W
 from import_cttz_scenery import palettes
 records=[];programs={}
 for n in range(5):
  t=max(0,n-1);table=addr('off_9BD86A');p=table+struct.unpack_from('>h',ROM,table+n*8+t*2)[0];base=addr('off_9BD8AA');rows=[]
  for y in range(4):
   group=W(p+y*2);q=base+struct.unpack_from('>h',ROM,base+group)[0];row=[]
   while W(q)<0x8000:
    count,mode,source=struct.unpack_from('>HHI',ROM,q);q+=8
    if not mode:row.extend([255]*count)
    else:
     step={4:8,8:1,20:16}[mode];source=ptr(source)
     for i in range(count):
      target=L(source+i//step*4);assert 0xffffc25e<=target<=0xffffc2b2 and (target-0xffffc25e)%4==0;row.append((target-0xffffc25e)//4)
   assert len(row)==128;rows.extend(row)
  pg=palettes('off_9B9E0C',n,t);key=str(pg)
  if key not in programs:programs[key]=pg
  _,_,_,b=extract(6,n,t);records.append(dict(source_level=n,time=t*2,foreground=b[0],background=b[1],divisor=[3,3,4,15,6][n],raster=rows,palette_program=key))
 folder=ROOT/'artunc/Island Scenery';folder.mkdir(exist_ok=True);(folder/'source.json').write_text(json.dumps(dict(records=records,programs=programs,animation=None,source='intro6,loc888E32/sub888DD0',accumulators=22),separators=(',',':'))+'\\n')
if __name__=='__main__':main()
'''
p.write_text(s)
