from pathlib import Path
s=Path('tools/test_world_native_contracts.py').read_text();s=s[:s.index(' tests={};total=0')]+''' for completed,index,seed in itertools.product((27,23,15,30,29),range(5),range(32)):
  for i in range(5):c.byte(0xFFC8+i,6 if completed>>i&1 else 1)
  c.word(0xFFE8,4);c.word(0x9FA4,index);long(0xF636,seed);c.byte(0x9FAD,0)
  invoke('World_AdvanceIndex');chosen=c.word(0x9FA4)
  assert not completed>>chosen&1,('Evening roulette selected finished attraction',completed,index,seed,chosen)
 print('All Evening choices eligible',flush=True)
if __name__=='__main__':
 try:scenario();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
''';Path('TEMPfolder/world_evening_eligibility.py').write_text(s.replace("ROOT=Path(__file__).resolve().parents[1]","ROOT=Path.cwd()"));
