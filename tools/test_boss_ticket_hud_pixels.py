"""Actual front HUD glyphs + full-ticket native MD marker/FS correctness.

Reuses the explicitly stationary real-server receipt fixture, never a timing
or gameplay acceptance substitute. No renderer/ACK predicates are bypassed.
"""
import hashlib,json,os,struct,sys
from pathlib import Path
import test_boss_frame_pipeline as base
import test_boss_native_arm_receipt as receipt
from test_32x_sonic import pixels
from build_title_art import png_pixels
ROOT=Path(__file__).resolve().parents[1]

def main(name,variant):
 values=((111111,111,7,1,11),(888888,888,8,8,48))[variant]
 score,rings,lives,minute,second=values
 payload=struct.pack('>2I',(score<<10)|(minute<<6)|second,(rings<<16)|(lives<<8))
 memory={};rows=[];_,_,sheet=png_pixels(ROOT/'artunc/HUD 32X.png',alpha=True)
 def opaque(image):
  expected=[]
  def glyph(sx,sy,x,y,h):
   for dy in range(h):
    for dx in range(8):
     r,g,b,a=sheet[sy+dy][sx+dx]
     if a:
      r,g,b=((v*31+127)//255 for v in(r,g,b));expected.append((x+dx,y+dy,(r<<11)|((g*2+1)<<5)|b))
  def number(value,count,x,y,small=False,zeros=False):
   for digit in(str(value).zfill(count)if zeros else str(value).rjust(count)):
    if digit!=' ':glyph(8+int(digit)*12,88 if small else 64,x,y,8 if small else 16)
    x+=8
  number(score,6,56,8);glyph(8,64,104,8,16);number(minute,1,56,24);glyph(128,64,64,24,16);number(second,2,72,24,zeros=True);number(rings,3,64,40);number(lives,2,48,208,small=True)
  return expected,sum(image[y][x]!=v for x,y,v in expected)
 def capture(ctx):
  memory['front_before']=pixels(ctx['c']);memory['before_FS']=ctx['state'].sample()[0]
  ctx['submit'](0x4001,struct.unpack('>4H',payload),0x4001)
  return None
 def physical(local):
  c=local['c'];ctx=local['ctx']
  # The host can stop after the real IRQ/FS latch but before returning the
  # following complete video image. Hold this stationary owned presentation
  # for one complete video; no new packet, ARM or MD commit is introduced.
  before=ctx['state'].sample()[0];c.run(1)
  assert ctx['state'].sample()[0]==before,'HUD observation introduced another presentation'
  actual=pixels(c);points,errors=opaque(actual)
  assert errors==0,('Front HUD glyph differs from bound payload',name,variant,errors,len(points))
  assert c.word(0x7ba4)==ctx['ticket'] and c.word(0x7ba6)==ctx['epoch']
  assert local['log'][3]==0x6027 and local['log'][4]&0x200
  assert local['vram'][0xfff0:0xfff2]==b'\xbe\xef'
  assert (struct.unpack_from('<H',receipt.t.state_chunks(c)[32],0x4a)[0]&1)==ctx['expected_bank']
  rows.append(dict(ticket=ctx['ticket'],epoch=ctx['epoch'],physical_FS=ctx['expected_bank'],
                   MD_marker='beef',opaque_HUD_pixels=len(points),pixel_errors=errors,full_tuple_ACK=0x6027))
 def native(ctx):
  # Original visible HUD stays unchanged while the newly owned frame is READY.
  current=pixels(ctx['c']);points,_=opaque(current)
  assert all(current[y][x]==memory['front_before'][y][x]for x,y,_ in points),'Unarmed HUD changed front image'
  assert ctx['state'].sample()[0]==memory['before_FS']
  ctx['hud']=payload;ctx['HUD_pixel_probe']=physical
  return receipt.proof(ctx)
 base.main(name,native_hook=native,rom_transform=receipt.transform,capture_hook=capture)
 assert len(rows)==1
 report=dict(passed=True,sha256=hashlib.sha256(Path(os.environ['ENGINE_TEST_ROM']).read_bytes()).hexdigest(),
             encounter=name,variant=variant,values=dict(score=score,rings=rings,lives=lives,minute=minute,second=second),
             rows=rows,unarmed_front_HUD_unchanged=True,real_native_IRQ_MD_replay=True,
             no_fake_ACK_or_FS=True,scope='Stationary actual-server ownership and source-HUD pixel proof; no gameplay or speed claim')
 (ROOT/f'32x/generated/test-boss-ticket-hud-{name}-{variant}.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
 os._exit(0)

if __name__=='__main__':main(sys.argv[1],int(sys.argv[2]))
