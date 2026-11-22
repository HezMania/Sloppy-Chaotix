from pathlib import Path
p=Path('tools/test_world_native_contracts.py');s=p.read_text();at=s.index(' for completed in range(32):');s=s[:at]+''' def source_rng(seed):
  seed=seed or 0x2A6D365A
  mixed=seed*41&0xffffffff
  low=((mixed&65535)+(mixed>>16))&65535
  return((low<<16)|(mixed&65535)),(seed&0xffff0000)|low
 max_tries=0
 for completed,index,seed in itertools.product(range(31),range(5),range(16)):
  for i in range(5):c.byte(0xFFC8+i,6 if completed>>i&1 else 1)
  c.word(0xFFE8,4);c.word(0x9FA4,index);c.byte(0x9FAD,0x15);long(0xF636,seed)
  expected=index;expected_seed=seed;tries=0
  while True:
   expected_seed,value=source_rng(expected_seed);expected+=((value>>4)&3)+1
   if expected>=5:expected=0
   tries+=1;assert tries<100000
   if not completed>>expected&1:break
  invoke('World_AdvanceIndex');assert c.word(0x9FA4)==expected and not completed>>expected&1,(completed,index,seed,expected,c.word(0x9FA4))
  assert ptr(0xF636)==expected_seed,('RNG draws changed by arbitrary retry bound or fallback',completed,index,seed,tries)
  assert c.byte(0x9FAD)==((0x15|1<<index)&~(1<<expected))
  max_tries=max(max_tries,tries)
 tests['evening_all31_progress_masks_5_indices_16_seeds_exact_RNG_draws']=31*5*16
 for i in range(5):c.byte(0xFFC8+i,6)
 c.word(0x9FA4,3);c.byte(0x9FAD,0x1f);long(0xF636,0x12345678);invoke('World_AdvanceIndex')
 assert(c.word(0x9FA4),c.byte(0x9FAD),ptr(0xF636))==(3,0x1f,0x12345678)
 tests['zero_eligible_progress_guard_without_rng_draw_or_state_change']=1
'''+s[at:];s=s.replace('checks=tests)','checks=tests,maximum_evening_rng_draws=max_tries)');p.write_text(s)
p=Path('tools/test_world_objects.py');s=p.read_text().replace("def scenario(region='auto',mode=1):","def scenario(region='auto',mode=1,time=2):");s=s.replace("c.word(0xFFE8,2)","c.word(0xFFE8,time)");s=s.replace(' c=boot()\n def ptr'," c=boot()\n completed=int(os.environ.get('WORLD_COMPLETED_MASK','0'),0);assert 0<=completed<=31\n for i in range(5):c.byte(0xFFC8+i,6 if completed>>i&1 else 1)\n def ptr");s=s.replace(" expected_zone=(2,3,4,6,5)[selected];", " assert completed==31 or not completed>>selected&1,('Physical roulette picked finished attraction',completed,selected)\n expected_zone=(2,3,4,6,5)[selected];");s=s.replace('report=dict(region=region,mode=mode,','report=dict(region=region,mode=mode,time=time,completed_mask=completed,');s=s.replace("out=ROOT/f'32x/generated/test-world-objects-{region}-{mode}.json';out.write_text", "out=ROOT/f'32x/generated/test-world-objects-{region}-{mode}-time{time}{\'-mask\'+str(completed)if completed else\'\'}.json'\n if time==2 and completed==0:(ROOT/f'32x/generated/test-world-objects-{region}-{mode}.json').write_text(json.dumps(report,indent=2)+'\\n')\n out.write_text");s=s.replace("print('REPORT '+json.dumps(report),flush=True);timer.cancel()", "print('REPORT '+json.dumps(report),flush=True);timer.cancel()\n assert max(int(v)for k,v in phase_holds.items()if int(k)<15)<=1,report");s=s.replace("int(sys.argv[2])if len(sys.argv)>2 else 1);", "int(sys.argv[2])if len(sys.argv)>2 else 1,int(sys.argv[3])if len(sys.argv)>3 else 2);");p.write_text(s)
