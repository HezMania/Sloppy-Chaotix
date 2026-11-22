from pathlib import Path
p=Path('tools/test_aa_32x.py');s=p.read_text();pos=s.index("if __name__=='__main__':")
s=s[:pos]+'''def busy(region,act=0,mode=1,fade=False):
 # Densest original parent-origin windows; real loader/handlers spawn children.
 sites=((514,3276),(960,1592),(748,636),(232,832),(984,1256))
 c=core(region,mode,act);cx,cy=sites[act];c.byte(0xf744,0)
 c.word(0xf700,cx);c.word(0xf704,cy)
 for p in(0xd000,0xd4a0):
  c.word(p+16,cx+160);c.word(p+20,cy+80);c.byte(p+0x2a,2)
  for off in(0x18,0x1a,0x1c):c.word(p+off,0)
  c.word(p+0x34,120)
 for _ in range(30):
  c.word(0xd034,120);c.word(0xd4d4,120);c.run(1)
 def pointer(a):return c.word(a)<<16|c.word(a+2)
 slots=range(0xd940,0xf500,74);ring=address('RingLoss');mapping=address('Map_AAObjects')
 burst=next(a for a in slots if not pointer(a));blank(c,burst);long(c,burst,ring)
 c.word(burst+16,c.word(0xd010));c.word(burst+20,c.word(0xd014)-24);c.word(0xfe20,99)
 if fade:c.byte(0xf56c,c.byte(0xf56c)|1)
 state=RenderState(c);start=c.word(0xfe04);first=previous=state.sample()[0]
 longest=held=peak=render_frames=player_frames=original_frames=0;seen=set();stalls=[];updates64=None
 for frame in range(600):
  c.word(0xd034,120);c.word(0xd4d4,120);c.run(1);current,models=state.sample()
  held=held+1 if current==previous else 0;longest=max(longest,held);previous=current
  if held>=2:stalls.append(frame)
  if frame==63:updates64=(c.word(0xfe04)-start)&65535
  active=[a for a in slots if pointer(a)];original=[a for a in active if pointer(a+12)==mapping]
  original_frames+=bool(original);seen.update(c.byte(a+0x22) for a in original)
  player_frames+=c.byte(0xd005)==2;peak=max(peak,sum(pointer(a)==ring for a in active))
  # Raw packet tags distinguish resident stage originals from common actors.
  raw=state.buffer.raw;offset=12
  while offset+5<state.size:
   kind,length=struct.unpack_from('<BI',raw,offset);offset+=5
   if kind==36:
    data=raw[offset:offset+length];p=state.labels['ObjectFrameCount']
    count=int.from_bytes(bytes((data[p+1],data[p],data[p+3],data[p+2])),'big')
    render_frames+=any((data[state.labels['ObjectFrame']+n*6+5]&0xc0)==0x80 for n in range(count));break
   offset+=length
 result=dict(region=region,act=act+1,mode=mode,power_fade=fade,rom_sha256=hashlib.sha256(ROM.read_bytes()).hexdigest(),
  video_frames=600,gameplay_updates=(c.word(0xfe04)-start)&65535,presented_frames=previous-first,longest_renderer_hold=longest,
  first64_updates=updates64,peak_rings=peak,original_frames=original_frames,original_render_frames=render_frames,models=sorted(seen),
  active_player_frames=player_frames,final_camera=[c.word(0xf700),c.word(0xf704)],stalls=stalls)
 (OUT/f'test-aa-busy-{region}-level{act+1}-mode{mode}{"-fade" if fade else ""}.json').write_text(json.dumps(result,indent=2)+'\\n')
 assert result['gameplay_updates']>=598 and longest<=1,result
 assert peak==32 and original_frames>=100 and render_frames>=100 and player_frames>=598,result
 if fade:assert updates64>=63,result
 return result

''' +s[pos:];s=s.replace("result=effects(arg[8:]", "result=busy(arg[5:],int(sys.argv[2])-1,int(sys.argv[3]),len(sys.argv)>4 and sys.argv[4]=='fade') if arg.startswith('busy-') else effects(arg[8:]")
p.write_text(s)
