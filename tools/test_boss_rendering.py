"""Independent original-pixel checks for the integrated resident boss kernels.

The in-memory candidate freezes controllers after root initialization. Real
CB_Queue and SH2 bank kernels draw every source frame; no shipping ROM is patched.
"""
import hashlib,json,os,struct,subprocess,sys,traceback
from pathlib import Path
import test_egg_barrier as t
from test_32x_sonic import patch_rom,physical_rom_offset,wait_mapped_title
from test_mm_32x import pixels,rgb
from test_ring_loss import RenderState
ROOT=t.ROOT;OUT=ROOT/'32x/generated'
CASES={'bbz':(2,0x204),'ssz':(3,0x304),'aa':(4,0x404),'cttz':(5,0x604),'final':(6,0x800),'kai':(7,0x800)}
def main(name):
 ring_mode=os.environ.get('BOSS_RENDER_RINGS')=='1'
 raw_rgb=os.environ.get('BOSS_RENDER_RAW_RGB555')=='1'
 report=json.loads((OUT/f'boss-{name}-render-source.json').read_text())
 source=json.loads((ROOT/f'exports/Chaotix Bosses/{name}-sprites.json').read_text())
 if ring_mode:
  common=json.loads((OUT/'object-frame-report.json').read_text());data=(OUT/'object-pixels.bin').read_bytes();rings=[]
  for phase in range(1,9):
   x,y,primitive,flip=common['models'][str(phase)][0];at,w,h=common['primitives'][primitive]
   rows=[data[at+yy*w:at+(yy+1)*w]for yy in range(h)]
   if flip&1:rows=[row[::-1]for row in rows]
   rings.append(dict(x=x,y=y,width=w,height=h,pixels=b''.join(rows).hex()))
  source['banks']={'2000':rings}
 candidate=bytearray(t.ROM.read_bytes());patch_rom(candidate,t.addr('CB_Actor'),struct.pack('>HI',0x4ef9,0xffffa300))
 alias=__import__('re').search(r'^([0-9A-F]{8})[^\n]*\bCB_SSZPanelActor:',t.LIST.read_text(),__import__('re').M)
 if alias:patch_rom(candidate,t.addr('CB_SSZPanelActor'),struct.pack('>HI',0x4ef9,0xffffa300))
 # A pixel oracle must observe completed stationary poses even when a busy
 # renderer misses a deadline. Keep that failure in the separate strict
 # timing fixture; disable obsolete-frame discard only in this in-memory ROM.
 shared=Path(os.environ.get('ENGINE_TEST_SH2_LISTING',OUT/'sh2.lst')).read_text()
 discard=int(__import__('re').search(r'^([0-9A-F]+)[^\n]*\bFrameStillCurrent:',shared,__import__('re').M)[1],16)
 at=physical_rom_offset(t.addr('Mars_SH2Program'),image=candidate,size=discard-0x06000000+6)+discard-0x06000000;candidate[at:at+6]=bytes.fromhex('e001000b0009')
 struct.pack_into('>H',candidate,0x18e,sum(struct.unpack('>'+str((len(candidate)-512)//2)+'H',candidate[512:]))&65535)
 t.em.test_rom=lambda:bytes(candidate)
 c=t.em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720)
 wait_mapped_title(c);t.press(c,3);c.run(480);c.word(0xa300,0x4e75)
 encounter,stage=CASES[name];stage=int(os.environ.get('BOSS_RENDER_STAGE_OVERRIDE',str(stage)),0)
 c.word(0xff8e,2);__import__('test_level_entry').request_stage(c,stage,encounter=encounter)
 settled=0
 for _ in range(1800):
  c.word(t.P+0x34,127);c.run(1)
  settled=settled+1 if c.byte(0xf600)==12 and c.byte(t.P+5)==2 else 0
  if settled==4:break
 assert settled==4,('Sprite fixture did not finish loading',name,c.byte(t.P+5))
 assert c.byte(0xf600)&0x7f==12 and c.word(0xfe10)==stage,('Entry',name,c.byte(0xf600),hex(c.word(0xfe10)))
 c.byte(0xf600,12)
 t.lng(c,t.P,t.addr('TTZ_Return'));t.lng(c,t.Q,0);t.lng(c,t.Q+74,0);c.byte(0xf744,1)
 for a in range(0xd940,0xf500,74):
  for off in range(74):c.byte(a+off,0)
 c.word(t.P+16,0);c.word(t.P+20,0)
 stem=ROOT/f'TEMPfolder/boss-display-fixture-{name}-{os.getpid()}'
 stem.with_suffix('.asm').write_text(f" org $FFFFA300\n movem.l d7/a6,-(sp)\n tst.b ($FFFF9CB5).w\n beq.s fixtureQueue\n clr.b ($FFFF9CB5).w\n jsr (${t.addr('CB_ResetPalette'):X}).l\nfixtureQueue: lea 8(a0),a6\n jsr (${t.addr('CB_Queue'):X}).l\n movem.l (sp)+,d7/a6\n rts\n")
 if ring_mode:
  stem.with_suffix('.asm').write_text(f" org $FFFFA300\n movem.l d7/a6,-(sp)\n move.b ($FFFF9CB7).w,(${t.addr('v_framebyte')|0xffff0000:08X}).w\n jsr (${t.addr('EB_QueueLostRing'):X}).l\n movem.l (sp)+,d7/a6\n rts\n")
 result=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True)
 assert not result.returncode,result.stdout+result.stderr
 for i,b in enumerate(stem.with_suffix('.bin').read_bytes()):c.byte(0xa300+i,b)
 c.byte(0x9cb5,1)
 obj=0xd940;a=obj+8;t.lng(c,obj,t.addr('CB_Actor'));c.word(a+4,0x8080)
 cx,cy=map(int,os.environ.get('BOSS_RENDER_POSITION','160,124').split(','));c.word(a+8,c.word(0xf700)+cx);c.word(a+12,c.word(0xf704)+cy)
 cases=checked=transparent_checked=border_checked=0;palette=report['source_initial_palette']
 scales=list(map(int,os.environ.get('BOSS_RENDER_SCALES','256,384').split(',')))
 if ring_mode:
  scales=[256];palette={int(v):int(k)for k,v in json.loads((ROOT/'artunc/Objects32X/Common Palette Slots.json').read_text()).items()}
 presentation=RenderState(c)
 for b,fs in source['banks'].items():
  for index,f in enumerate(fs):
   if os.environ.get('BOSS_RENDER_POSE') and f'{b}:{index}'!=os.environ['BOSS_RENDER_POSE']:continue
   if not f['width'] or not f['height']:continue
   raw=bytes.fromhex(f['pixels']);w=f['width'];h=f['height']
   for scale in scales:
    scale_y=int(os.environ.get('BOSS_RENDER_SCALE_Y',str(scale)))
    for flip in range(1 if ring_mode else 4):
     t.lng(c,a+0x10,int(b)|(0x100 if (scale,scale_y)!=(256,256) else 0));c.word(a+0x20,index<<8|flip)
     c.word(a+0x3c,scale);c.word(a+0x3e,scale_y)
     if ring_mode:c.byte(0x9cb7,index*4)
     before=presentation.sample()[0]
     observed=None;expected_tag=(0xDC80 if name=='ssz' and os.environ.get('BOSS_RENDER_RETAIL_SSZ_DEPTH')=='1' else 0xE480)|report['frame_ids'][f'{b}:{index}']|(flip<<8)
     if ring_mode:expected_tag=0xDC20
     for elapsed in range(int(os.environ.get('BOSS_RENDER_WAIT','240'))):
      c.run(1)
      count=presentation.sample()[0]
      snapshot_raw=presentation.buffer.raw;pos=12
      while pos+5<len(snapshot_raw):
       kind,length=struct.unpack_from('<BI',snapshot_raw,pos);pos+=5
       if kind==36:
        ram=t.swapped(snapshot_raw[pos:pos+length]);break
       pos+=length
      n=struct.unpack_from('>I',ram,presentation.labels['ObjectFrameCount'])[0]
      tags=[struct.unpack_from('>H',ram,presentation.labels['ObjectFrame']+j*6+4)[0]for j in range(n)]
      if observed is None and expected_tag in tags:observed=count
      if elapsed>=12 and observed is not None and (count-observed)&0xffffffff>=2:break
     else:
      cs=t.state_chunks(c);(OUT/f'boss-{name}-render-timeout.ram').write_bytes(t.swapped(cs[36]))
      for part in(26,29,36):(OUT/f'boss-{name}-render-timeout-{part}.bin').write_bytes(cs[part])
      print('TIMEOUT',before,count,observed,tags,'PCs',*[hex(struct.unpack_from('<I',cs[k],64)[0])for k in(26,29)],'slave',[hex(v)for v in struct.unpack_from('<16I',cs[29])],flush=True)
      raise AssertionError(('Pixel fixture did not complete two presentations',name,b,index,scale,flip))
     actual=pixels(c)
     frame_chunks=t.state_chunks(c);framebuffer=t.swapped(frame_chunks[37])
     display=(struct.unpack_from('<H',frame_chunks[32],0x4a)[0]&1)*131072
     xanchor=-f['x']-w if flip&1 else f['x'];yanchor=-f['y']-h if flip&2 else f['y']
     x0=cx+int(xanchor*256/scale);y0=cy+int(yanchor*256/scale_y)
     dw=(w*256+scale-1)//scale;dh=(h*256+scale_y-1)//scale_y
     if os.environ.get('BOSS_RENDER_BORDER_PROOF')=='1':
      # The source canvas excludes any storage padding. Verify the nearby
      # untouched framebuffer too, so a width50/stride52 mirror cannot pass
      # solely by drawing the50 expected pixels correctly.
      for y in range(max(0,y0-4),min(224,y0+dh+4)):
       for x in range(max(0,x0-4),min(320,x0+dw+4)):
        if x0<=x<x0+dw and y0<=y<y0+dh:continue
        if 16<=x<128 and(8<=y<56 or 192<=y<224):continue
        line=struct.unpack_from('>H',framebuffer,display+y*2)[0]*2
        assert framebuffer[display+line+x]==0,('Source padding/outer border written',name,b,index,scale,flip,x,y)
        border_checked+=1
     for dy in range(dh):
      y=y0+dy
      if not 0<=y<224:continue
      sy=dy*scale_y>>8
      if sy>=h:continue
      if flip&2:sy=h-1-sy
      for dx in range(dw):
       x=x0+dx
       if not 0<=x<320 or (16<=x<128 and (8<=y<56 or 192<=y<224)):continue
       sx=dx*scale>>8
       if sx>=w:continue
       if flip&1:sx=w-1-sx
       color=raw[sy*w+sx]
       if not color:
        line=struct.unpack_from('>H',framebuffer,display+y*2)[0]*2
        if framebuffer[display+line+x]!=0:
         c.save_frame(str(OUT/f'boss-{name}-alpha-failure.png'))
         for part in (26,29,36,37):(OUT/f'boss-{name}-alpha-failure-{part}.bin').write_bytes(frame_chunks[part])
         raise AssertionError(('Transparent sprite pixel left 32X artwork',name,b,index,scale,flip,x,y,framebuffer[display+line+x]))
        transparent_checked+=1;continue
       if raw_rgb:
        line=struct.unpack_from('>H',framebuffer,display+y*2)[0]*2
        slot=framebuffer[display+line+x]
        expected_slot=report['source_color_map'][str(color)]
        hardware=struct.unpack_from('<H',frame_chunks[38],slot*2)[0]
        assert slot==expected_slot and (hardware&0x7fff)==(palette[color]&0x7fff),('Raw source/palette',name,b,index,scale,flip,x,y,slot,expected_slot,hex(hardware),hex(palette[color]))
        assert bool(hardware&0x8000)==bool(palette[color]&0x8000),('Through-bit ownership',color,slot,hex(hardware),hex(palette[color]))
        checked+=1
        continue
       if actual[y][x]!=rgb(palette[color]):
        c.save_frame(str(OUT/f'boss-{name}-render-failure.png'))
        cs=t.state_chunks(c)
        slot=report['source_color_map'][str(color)]
        print('Palette mismatch?',color,slot,hex(struct.unpack_from('<H',cs[38],slot*2)[0]),hex(palette[color]),flush=True)
        (OUT/f'boss-{name}-render-failure.ram').write_bytes(t.swapped(cs[36]))
        print('SH2 PCs',*[hex(struct.unpack_from('<I',cs[k],64)[0])for k in(26,29)],'master regs',[hex(v)for v in struct.unpack_from('<16I',cs[26])],'slave regs',[hex(v)for v in struct.unpack_from('<16I',cs[29])],'hook',bytes(c.byte(0xa300+i)for i in range(len(stem.with_suffix('.bin').read_bytes()))).hex(), 'expectedhook',stem.with_suffix('.bin').read_bytes().hex(),flush=True)
        raise AssertionError((name,b,index,scale,flip,x,y,hex(actual[y][x]),hex(rgb(palette[color])), 'marsStatus',[hex(c.word(v))for v in (0xf580,0xf582,0xf584,0xf59a,0xf59c,0xf59e,0xf5b0,0xf5b2)],'packetCount',c.word(0xf590),'records',[(hex(c.word(0xc800+j*6)),hex(c.word(0xc802+j*6)),hex(c.word(0xc804+j*6)))for j in range(min(4,c.word(0xf590)))],'GM',c.byte(0xf600),'enum',c.byte(0xff8d),'cam',c.word(0xf700),c.word(0xf704),'cb',hex(t.lng(c,obj))))
       checked+=1
     cases+=1
 c.save_frame(str(OUT/f'boss-{name}-artwork.png'))
 proof=dict(passed=True,raw_framebuffer_RGB555=raw_rgb,encounter=name,rom_sha256=hashlib.sha256(t.ROM.read_bytes()).hexdigest(),rendered_cases=cases,source_opaque_pixel_checks=checked,transparent_pixel_checks=transparent_checked,outer_border_checks=border_checked,position=[cx,cy],pose_filter=os.environ.get('BOSS_RENDER_POSE'),ring_special=ring_mode,scales=scales,scale_y_override=os.environ.get('BOSS_RENDER_SCALE_Y'),flips=1 if ring_mode else 4,scope='Frozen pixel fixture with obsolete-frame discard disabled in memory; no gameplay or timing conclusions.')
 suffix='' if (cx,cy)==(160,124) and not os.environ.get('BOSS_RENDER_POSE') else f'-clip-{cx}-{cy}-'+os.environ.get('BOSS_RENDER_POSE','all').replace(':','-')
 if scales!=[256,384] or os.environ.get('BOSS_RENDER_SCALE_Y'):suffix+='-scale-'+','.join(map(str,scales))+'-y'+os.environ.get('BOSS_RENDER_SCALE_Y','same')
 if ring_mode:suffix+='-rings'
 if raw_rgb:suffix+='-raw-rgb555'
 (OUT/f'test-boss-{name}-rendering{suffix}.json').write_text(json.dumps(proof,indent=2)+'\n');print(json.dumps(proof),flush=True)
if __name__=='__main__':
 try:main(sys.argv[1]);sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)



