from pathlib import Path
s=Path('tools/test_combi_repeated.py').read_text()
a=s.index(' original_tags=')
s=s[:a]+'''
 right=next(a for a in range(0xd940,0xf500,74)if ptr(a)==address('World_ClawFollower'))
 jaw_bad=[];closing=[];opening=[];dirt_checks=[];seeded=[];video_memory_unchanged=[]
 def chunks():
  assert c.dll.retro_serialize(buf,size);raw=bytearray(buf.raw);at=12;parts={}
  while at+5<size:
   k,n=struct.unpack_from('<BI',raw,at);at+=5
   if k in(3,36,37):
    d=raw[at:at+n];v=bytearray(n);v[::2]=d[1::2];v[1::2]=d[::2];parts[k]=(at,v)
   at+=n
  return raw,parts
 def seed_dirt():
  raw,parts=chunks();pos,data=parts[37];seeded.clear()
  for bank in range(2):
   base=bank*131072
   for y in range(212,216):
    row=base+struct.unpack_from('>H',data,base+y*2)[0]*2+304
    data[row:row+8]=bytes([0xa5])*8;seeded.extend(range(row,row+8))
  raw[pos:pos+len(data):2]=data[1::2];raw[pos+1:pos+len(data):2]=data[::2]
  b=C.create_string_buffer(bytes(raw),len(raw));c.dll.retro_unserialize.argtypes=[C.c_void_p,C.c_size_t];c.dll.retro_unserialize.restype=C.c_bool
  assert c.dll.retro_unserialize(b,len(raw))
  return bytes(parts[3][1][:0xc000])
 def check_dirt(before):
  c.run(6);raw,p=chunks();left=sum(p[37][1][i]!=0 for i in seeded);dirt_checks.append(left)
  video_memory_unchanged.append(bytes(p[3][1][:0xc000])==before)
  print('CLEANUP',len(dirt_checks),'stale pixels',left,'MD art unchanged',video_memory_unchanged[-1],flush=True)
 def jaws():
  state=c.word(root+0x30);phase=c.byte(root+0x22)-address('WORLD_Frame_Claw0');rp=c.byte(right+0x22)-address('WORLD_Frame_91_2')
  if phase!=rp:jaw_bad.append((state,phase,rp))
  if state in(4,5)and(not closing or closing[-1]!=phase):closing.append(phase)
  if state==8 and(not opening or opening[-1]!=phase):opening.append(phase)
'''+s[a:]
s=s.replace(' c.buttons.add(8);c.run(2);c.buttons.clear();assert', ' before_art=seed_dirt()\n c.buttons.add(8);c.run(2);c.buttons.clear();assert',1)
s=s.replace('  c.run(1);state=c.word(root+0x30);states.add(state)', '  c.run(1);jaws();state=c.word(root+0x30);states.add(state)',1)
s=s.replace(' c.run(100);c.save_frame', ' check_dirt(before_art)\n c.run(100);c.save_frame',1)
s=s.replace("([1,3,6,choice]if leader==0 else[7,3,choice])", "([1,3,6,1,2,3,6,choice]if leader==0 else[7,3,2,7,choice])")
s=s.replace('  c.buttons.add(8);c.run(2);c.buttons.clear()', '  before_art=seed_dirt()\n  c.buttons.add(8);c.run(2);c.buttons.clear()',1)
s=s.replace('  for _ in range(700):\n   c.run(1)', '  for _ in range(700):\n   c.run(1);jaws()',1)
s=s.replace('  c.run(100);assert', '  check_dirt(before_art)\n  c.run(100);c.save_frame(str(ROOT/f\'TEMPfolder/combi-cleanup-{leader}-{len(repeated)}.png\'));assert',1)
s=s.replace(' result=dict(passed=True,', ' result=dict(passed=not jaw_bad and not any(dirt_checks)and all(video_memory_unchanged),jaw_mismatches=jaw_bad[:8],closing_phases=closing,opening_phases=opening,stale_pixels_after_handoffs=dirt_checks,md_art_unchanged=all(video_memory_unchanged),')
s=s.replace('test-combi-repeated-', 'test-combi-cleanup-')
s=s.replace("print('PASS',result,flush=True)", "print('RESULT',result,flush=True)\n assert result['passed'],result")
Path('tools/test_combi_cleanup.py').write_text(s)
