"""Validate original Speed Slider raster programs, dynamic layouts and native art."""
import ctypes as C,json,os,struct,sys,traceback,subprocess
from pathlib import Path
import test_sound as emulator
from test_32x_sonic import address
ROOT=Path(__file__).resolve().parents[1]

def scenario(region):
 emulator.test_rom=lambda:(ROOT/'sonic-engine.32x').read_bytes()
 core=emulator.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
 data=json.loads((ROOT/'artunc/SSZ Scenery/source.json').read_text())
 meta=json.loads((ROOT/'levels/ssz-import.json').read_text())['levels']
 sine=struct.unpack('>256h',(ROOT/'artunc/SSZ Scenery/Sine.bin').read_bytes())
 def long(a,v):core.word(a,v>>16);core.word(a+2,v)
 def signed(v):return v-65536 if v&32768 else v
 def resume():
  if core.word(0xf63a):
   core.buttons.add(3);core.run(2);core.buttons.clear();core.run(2)
   assert not core.word(0xf63a),'Pause did not release'
 def vram():
  core.dll.retro_serialize_size.restype=C.c_size_t
  size=core.dll.retro_serialize_size();state=C.create_string_buffer(size)
  assert core.dll.retro_serialize(state,size)
  pos=12
  while pos+5<size:
   kind,length=struct.unpack_from('<BI',state.raw,pos);pos+=5
   if kind==3:
    source=state.raw[pos:pos+length];result=bytearray(length)
    result[::2]=source[1::2];result[1::2]=source[::2];return result
   pos+=length
  raise AssertionError('Missing native VRAM')
 core.run(720);core.buttons.add(3);core.run(2);core.buttons.clear();core.run(480)
 checked=0;animated=0;palette_checked=0;states=set()
 for level in range(1,6):
  for time in range(4):
   core.word(0xff90,time*2);core.word(0xfe10,0x300+level-1);core.word(0xfe02,1);core.run(480)
   assert core.byte(0xf600)==12,('Level entry',level,time,core.byte(0xf600))
   display=address('DisplaySprite');long(0xd000,display)
   for slot in range(1,128):long(0xd000+slot*0x4a,0)
   core.byte(0xd022,1);core.byte(0xd02a,0);core.word(0xff84,0);core.byte(0xf744,0)
   stage=data['stages'][(level-1)*4+time]
   for x,y in ((stage['origin']+128,200),(stage['threshold']+64,900),(stage['threshold']-32,1300),(stage['palette_area'][0]+32,600),(0,400)):
    resume()
    core.byte(0xf744,0)
    core.word(0xf700,x);core.word(0xf704,y)
    core.word(0xd010,x+160);core.word(0xd014,y+96);core.run(20)
    # PAL video callbacks can land during the next native raster calculation.
    # Freeze subsequent deformations and let that calculation complete, so its
    # accumulators and all 224 output words describe the same gameplay update.
    core.byte(0xf744,1);core.word(0xf63a,1);core.run(2)
    cx,cy=core.word(0xf700),core.word(0xf704)
    by=(cy*stage['first'][0]//stage['first'][1] if cy<stage['split'] else (cy-stage['split'])*stage['second'][0]//stage['second'][1]+stage['base'])
    by=min(stage['maxy'],by)
    assert core.word(0xf70c)==by,('Y parallax',level,time,cy,by,core.word(0xf70c))
    state=int(cx>stage['threshold']);assert core.word(0xffa6)==state
    states.add(state);raster=stage['rasters'][state]
    tick=core.word(0xffa0)*65536+core.word(0xffa2)
    for index,(coefficient,rate) in enumerate(data['accumulators']):
     actual=core.word(0x9f20+index*4)*65536+core.word(0x9f22+index*4)
     value=(((stage['origin']-cx)*coefficient<<11)+rate*tick)&0xffffffff
     assert actual==value,('Original scroll accumulation',level,time,cx,index,actual,value)
    palette_id=next(i for threshold,i in stage['palette_regions'][state] if threshold<0 or by<threshold)
    region_colors=data['palette_regions'][str(palette_id)]
    colors={i*2:v for i,v in enumerate(region_colors['colors'])}
    for program,start in ((stage['palette_primary'][int(stage['palette_area'][0]<=cx<stage['palette_area'][1])],0xffac),(region_colors['program'],0xffb0)):
     if not program:continue
     elapsed=(tick-(core.word(start)*65536+core.word(start+2)))&0xffffffff
     for color in data['palette_programs'][program]:colors[color['destination']]=color['frames'][elapsed%len(color['frames'])]
    for destination,color in colors.items():
     assert core.word(0xfb00+destination)==color,('Source palette',level,time,by,destination,core.word(0xfb00+destination),color,palette_id,core.word(0xffaa),tick,core.word(0xffb0)*65536+core.word(0xffb2))
     palette_checked+=1
    expected=[0 if i==255 else core.word(0x9f20+i*4) for i in raster['rows'][by:by+224]]
    for top,bottom,phase,amplitude,step,rate in raster['waves']:
     first=max(0,top-by);last=min(224,bottom-by)
     if first>=last:continue
     p=(core.word(0x9f20+192+phase*2)-rate)&65535
     for line in range(first,last):
      expected[line]=(expected[line]-((sine[p&255]<<amplitude)>>16))&65535;p=(p-step)&65535
    for line,value in enumerate(expected):
     assert core.word(0xcc00+line*4)==(-cx)&65535,('FG scroll',level,time,line)
     assert core.word(0xcc02+line*4)==value,('BG scroll',level,time,line,core.word(0xcc02+line*4),value)
     checked+=1
    variant='MD' if time<2 else 'SN'
    patch=(ROOT/f'levels/ssz{level}-{variant.lower()} Background {state}.bin').read_bytes()
    for row in range(len(patch)//4):
     ptr=core.word(0x800a+row*4)
     assert bytes(core.byte(ptr+j) for j in range(4))==patch[row*4:row*4+4],('BG patch',level,time,state,row)
   info=next(v for v in meta if v['level']==level and v['variant']==variant)
   core.byte(0xf744,0)
   resume()
   remap={int(k):v for k,v in info['source_tile_remap'].items()}
   for _ in range(22):
    core.run(1);actual=vram()
    for g,group in enumerate(data['animations']):
     if g==4 and level<4:continue
     cursor=core.byte(0xf7b0+g*2)
     assert 1<=cursor<=len(group['frames']),('Animation cursor',level,time,g,cursor)
     pose=bytes.fromhex(group['frames'][cursor-1])
     for i in range(len(pose)//32):
      old=group['destination']+i
      if old in remap:
       at=remap[old]*32
       assert actual[at:at+32]==pose[i*32:i*32+32],('Animated tile',level,time,g,cursor,old,at,actual[at:at+32].hex(),pose[i*32:i*32+32].hex())
       animated+=1
 return dict(stage_time_variants=20,original_raster_lines_checked=checked,animated_tiles_checked=animated,source_palette_colors_checked=palette_checked,background_states=sorted(states),original_y_parallax=True)

def main():
 if len(sys.argv)>1:
  try:print('REPORT '+json.dumps(scenario(sys.argv[1])),flush=True);os._exit(0)
  except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
 result={}
 for region in ('auto','pal'):
  p=subprocess.run([sys.executable,__file__,region],cwd=ROOT,capture_output=True,text=True)
  assert not p.returncode,p.stdout+p.stderr
  result[region]=json.loads(next(l[7:] for l in p.stdout.splitlines() if l.startswith('REPORT ')))
 (ROOT/'32x/generated/test-ssz-scenery-report.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':main()
