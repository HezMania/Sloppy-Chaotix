from pathlib import Path
s=Path('tools/test_combi_replacement.py').read_text().replace('def main(choice,time,leader=0,kind="pair"):', 'def main(choice,time,leader=0,kind="pair",entryx=1440):')
s=s.replace(' def start():\n  tap(5,100);', ' def start():\n  c.word(0xf700,entryx)\n  tap(5,170);')
s=s.replace('assert c.word(0xf704)==144', 'assert c.word(0xf704)==144 and c.word(0xf700)==1552')
s=s.replace('tap(1,12);assert', 'tap(1,120);assert')
s=s.replace('if c.byte(0xfff7)==1:break', 'if state==0 and c.byte(0xfff6)==choice:break')
s=s.replace("c.save_frame(str(ROOT/f'TEMPfolder/combi-bay-{choice}-state{state}.png'))", "c.save_frame(str(ROOT/f'TEMPfolder/combi-live-{leader}-{choice}-{entryx}-state{state}.png'))")
s=s.replace("c.save_frame(str(ROOT/f'TEMPfolder/combi-sweep-{choice}-{time}.png'))", "c.save_frame(str(ROOT/f'TEMPfolder/combi-live-{leader}-{choice}-{entryx}-sweep.png'))")
s=s.replace(" states={2};captures=set();cord_frames=set()", '''
 # A running object and unrelated hub values must survive the handoff.
 sent=next(a for a in range(0xd940,0xf500,74)if not ptr(a))
 for n,v in enumerate(bytes.fromhex('5278a3f04e75')):c.byte(0xa3c0+n,v)
 c.word(0xa3f0,100);c.word(sent,0xff);c.word(sent+2,0xa3c0)
 c.word(0xfe26,0);c.word(0xfe28,12345);c.word(0xfe20,42)
 c.word(0xa3f2,0x5a3c)
 states={2};captures=set();cord_frames=set()''')
s=s.replace('  c.run(1);state=c.word(root+0x30);states.add(state)', '''  c.run(1);state=c.word(root+0x30);states.add(state)
  assert c.word(0xfe02)==0 and c.byte(0xf600)==12,'Hub restart/fade requested'
  assert ptr(sent)==0xffa3c0 and c.word(0xa3f2)==0x5a3c,'Running level object/state reset'
  assert c.word(0xfe28)==12345 and c.word(0xfe20)==42,'Score/rings reset' ''')
s=s.replace(' c.run(360);assert', " assert c.word(0xa3f0)>100 and c.word(0xfff7)==0\n c.run(100);c.save_frame(str(ROOT/f'TEMPfolder/combi-live-{leader}-{choice}-{entryx}-delivered.png'));assert")
s=s.replace("test-combi-replace-{leader}-{choice}-{kind}-{time}.json", "test-combi-live-{leader}-{choice}-{kind}-{time}-{entryx}.json")
s=s.replace('passed=True,leader=', 'passed=True,seamless_no_restart=True,hub_objects_score_rings_preserved=True,fixed_camera_x=1552,entry_camera_x=entryx,leader=')
s=s.replace('main(int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4])', 'main(int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],int(sys.argv[5]))')
Path('tools/test_combi_seamless.py').write_text(s)
