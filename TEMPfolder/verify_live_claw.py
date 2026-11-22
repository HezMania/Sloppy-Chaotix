from pathlib import Path
p=Path('tools/test_combi_seamless.py');s=p.read_text();s=s.replace(' states={2};captures=set();cord_frames=set()', '''
 def claw_gold():
  raw,w,h,pitch,fmt=c.frame;cx=c.word(root+16)-c.word(0xf700);cy=c.word(root+20)-c.word(0xf704);count=0
  for y in range(max(0,cy-36),min(h,cy+36)):
   for x in range(max(0,cx-36),min(w,cx+36)):
    if fmt==1:b,g,r,_=raw[y*pitch+x*4:y*pitch+x*4+4]
    else:
     v=struct.unpack_from('<H',raw,y*pitch+x*2)[0];r=((v>>11)&31)*255//31;g=((v>>5)&63)*255//63;b=(v&31)*255//31
    count+=r>=150 and g>=100 and b<120
  return count
 gold=[];states={2};captures=set();cord_frames=set()''')
s=s.replace("  if c.byte(0xfff7)","  if c.byte(0xfff7)")
s=s.replace("  if state==0 and c.byte(0xfff6)==choice:break", "  if state==8:\n   gold.append(claw_gold());assert gold[-1]>=5,'Claw disappeared during live bank handoff'\n  if state==0 and c.byte(0xfff6)==choice:\n   gold.append(claw_gold());assert gold[-1]>=5,'Claw disappeared at handoff completion'\n   break")
s=s.replace('passed=True,seamless_no_restart=', 'passed=True,minimum_visible_claw_gold_pixels=min(gold),seamless_no_restart=')
p.write_text(s)
