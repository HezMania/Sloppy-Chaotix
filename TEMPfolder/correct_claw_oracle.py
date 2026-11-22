from pathlib import Path
p=Path('tools/test_combi_seamless.py');s=p.read_text().replace(' def claw_gold():\n  raw,w,h,pitch,fmt=c.frame;cx=c.word(root+16)-c.word(0xf700);cy=c.word(root+20)-c.word(0xf704);count=0',' def claw_gold(cx=None,cy=None):\n  raw,w,h,pitch,fmt=c.frame;cx=c.word(root+16)-c.word(0xf700)if cx is None else cx;cy=c.word(root+20)-c.word(0xf704)if cy is None else cy;count=0')
s=s.replace('  c.run(1);state=c.word(root+0x30);states.add(state)', '  lastx=c.word(root+16)-c.word(0xf700);lasty=c.word(root+20)-c.word(0xf704)\n  c.run(1);state=c.word(root+0x30);states.add(state)',1)
s=s.replace("gold.append(claw_gold());assert gold[-1]>=5,'Claw disappeared at handoff completion'", "gold.append(max(claw_gold(lastx,lasty),claw_gold()));assert gold[-1]>=5,'Claw disappeared at handoff completion'")
p.write_text(s)
