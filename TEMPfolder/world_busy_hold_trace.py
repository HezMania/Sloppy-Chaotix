from pathlib import Path
p=Path('tools/test_world_busy.py');s=p.read_text().replace('committed=False;raw_visible=0','committed=False;raw_visible=0;hold_trace=[]');s=s.replace('  source=[a for a in active if ptr(a+12)', '''  if held>1 and len(hold_trace)<24:
   pop=[(c.byte(a+0x2c),c.word(a+0x3a),c.word(a+0x3e))for a in active if ptr(a)==address('World_Obj274')and 0x28<=c.byte(a+0x2c)<=0x38 and c.word(a+16)>=2816]
   hold_trace.append(dict(video_frame=frame,held=held,native_count=c.word(0xFE04),ring_count=sum(ptr(a)==ring for a in active),selection=c.word(0x9FA4),pop_states=pop))
  source=[a for a in active if ptr(a+12)''');s=s.replace('positions=len(positions))','positions=len(positions),hold_trace=hold_trace)');p.write_text(s)
