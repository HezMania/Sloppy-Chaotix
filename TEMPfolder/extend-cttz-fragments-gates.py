from pathlib import Path
p=Path('tools/build_32x_cttz.py');s=p.read_text();needle=" public_count=len(models);springs={}"
new=""" # Preserve the original triggered bridge's four disjoint 32px strips.
 triggered=compound(40,0x9d9198);parent={}
 for b,f,dx,dy,flags in triggered:
  image=source['banks'][str(b)][f];width=image['width']
  for k,value in enumerate(bytes.fromhex(image['pixels'])):
   if not value:continue
   x=image['x']+k%width;y=image['y']+k//width
   if flags&1:x=-x-1
   if flags&2:y=-y-1
   parent[dx+x,dy+y]=value
 bounds=[min(x for x,y in parent),min(y for x,y in parent),max(x for x,y in parent)+1,max(y for x,y in parent)+1]
 assert bounds[2]-bounds[0]==128,bounds
 source['banks']['1001']=[]
 for piece in range(4):
  pixels=bytes(parent.get((bounds[0]+piece*32+x,bounds[1]+y),0)for y in range(bounds[3]-bounds[1])for x in range(32))
  source['banks']['1001'].append(dict(x=-16,y=bounds[1],width=32,height=bounds[3]-bounds[1],pixels=pixels.hex()))
  names[f'CTTZ_Frame_144_{piece+1}']=len(models);models.append((raw(1001,piece),256))
 for pose,address in enumerate((0x89ce52,0x89ce56)):
  names[f'CTTZ_Frame_180_{pose}']=len(models);models.append((compound(45,address),256))
 public_count=len(models);springs={}"""
assert needle in s;s=s.replace(needle,new)
needle=" contract=dict(source=source,palettes=palettes,models=models,names=names,"
new=""" ordinary_count=len(models);private_gates=[]
 for kind,count in (('08C',3),('090',6)):
  for pose in range(count):
   original=names[f'CTTZ_Frame_{kind}_{pose}'];indices=[original]
   for scale in (0x124,0x155,0x199,0x200,0x2aa,0x400,0x800):
    indices.append(len(models));models.append((models[original][0],scale))
   private_gates.extend(indices)
 contract=dict(source=source,palettes=palettes,models=models,names=names,"""
assert needle in s;s=s.replace(needle,new)
s=s.replace("runtime=dict(bridge_bounds=[x0,y0,x1,y1],d8_source=[40,34],d8_inverse_scales=list(range(256,497,2))))","runtime=dict(bridge_bounds=[x0,y0,x1,y1],triggered_bridge_bounds=bounds,ordinary_count=ordinary_count,private_gate_indices=private_gates,d8_source=[40,34],d8_inverse_scales=list(range(256,497,2))))")
p.write_bytes(s.encode('ascii'))
