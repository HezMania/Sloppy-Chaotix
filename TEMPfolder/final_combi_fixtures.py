from pathlib import Path
p=Path('tools/test_combi_seamless.py');s=p.read_text().replace('assert c.word(0xf704)==144 and c.word(0xf700)==1552', 'assert c.word(0xf704)==144 and c.word(0xf700)==1552\n  assert c.word(0xd010)==1600 and c.word(0xd014)==(173 if leader==1 else 169)');p.write_text(s)
p=Path('tools/test_combi_seamless_matrix.py');s=p.read_text().replace("env['ENGINE_TEST_ROM']=str(r/'TEMPfolder/combi-seamless.32x');env['ENGINE_TEST_LISTING']=str(r/'TEMPfolder/combi-seamless.lst')", "env.setdefault('ENGINE_TEST_ROM',str(r/'TEMPfolder/combi-seamless-muted.32x'));env.setdefault('ENGINE_TEST_LISTING',str(r/'TEMPfolder/combi-seamless-muted.lst'))");p.write_text(s)
s=Path('tools/test_combi_seamless.py').read_text();at=s.index(' expected=(1,0)');s=s[:at]+'''
 repeated=[choice]
 for next_choice in ([1,3,6,choice]if leader==0 else[7,3,choice]):
  order=start();target=1600+32*order.index(next_choice)
  for _ in range(160):
   x=c.word(root+16);v=c.word(0x9fba);v=v-65536 if v&32768 else v
   if x+2*v==target:break
   c.run(1)
  else:raise AssertionError('Re-entry target unreachable')
  c.buttons.add(8);c.run(2);c.buttons.clear()
  for _ in range(700):
   c.run(1)
   assert c.word(0xfe02)==0 and ptr(sent)==0xffa3c0 and c.word(0xa3f2)==0x5a3c
   assert c.word(0xfe28)==12345 and c.word(0xfe20)==42
   if c.word(root+0x30)==0 and c.byte(0xfff6)==next_choice:break
  else:raise AssertionError('Repeated delivery did not finish')
  c.run(100);assert c.byte(0xffe3)==leader+1 and ptr(0xd4a0)==address('TailsFollower')
  assert tempo()==[0x35,0x26,0x46,0x25][time//2]
  repeated.append(next_choice)
 print('REPEATED',leader,repeated,flush=True)
'''+s[at:];s=s.replace('test-combi-live-{leader}', 'test-combi-repeated-{leader}').replace('passed=True,minimum_visible_claw_gold_pixels=', 'passed=True,repeated_acquisitions=repeated,minimum_visible_claw_gold_pixels=')
Path('tools/test_combi_repeated.py').write_text(s)
