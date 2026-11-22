from pathlib import Path
s=Path('tools/test_combi_bay.py').read_text()
s=s.replace('def main(choice,time):','def main(choice,time,leader=0,kind="pair"):')
s=s.replace(' c.word(0xf700,1552);seed_grounded_spawn', '''
 if kind!="solo":
  initial_follower=1 if leader!=1 else 2
  initial_leader=leader
  if kind=="swap":initial_leader=0;initial_follower=leader
  c.byte(0xffe3,initial_leader+1);c.byte(0xfff6,initial_follower if initial_follower else 7)
  c.word(0xff84,5 if 2 in(initial_leader,initial_follower)else 3 if initial_leader==1 else 1)
  enter_stage(c,0x800)
  if kind=="swap":
   c.word(0xf500,6);c.word(0xd4b0,1744);c.word(0xd4b4,169);c.word(0xd4d4,0)
   c.buttons.add(1);c.run(2);c.buttons.clear();c.run(2)
 c.word(0xf700,1552);seed_grounded_spawn''',1)
s=s.replace('assert sorted(order)==list(range(1,7)),order','assert sorted(order)==[i for i in range(1,8)if i!=(leader or 7)],(leader,order)')
s=s.replace('for _ in range(4 if choice==1 else 1):','for _ in range(1):')
s=s.replace('if choice==1:assert len({tuple(d)for d in orders})>1','')
s=s.replace("if c.byte(0xfff6):break", "if c.byte(0xfff7)==1:break")
s=s.replace("expected=(1,0)if choice==2 else(0,1)","expected=(1,0)if (leader==1 or (choice==2 and leader!=2))else(0,1)")
s=s.replace("assert c.byte(0xfff6)==choice and set", "assert c.byte(0xffe3)==leader+1\n assert c.byte(0xfff6)==choice and set")
s=s.replace("test-combi-bay-{choice}-{time}.json","test-combi-replace-{leader}-{choice}-{kind}-{time}.json")
s=s.replace("passed=True,choice=choice,time=time,", "passed=True,leader=leader,choice=choice,kind=kind,time=time,")
s=s.replace("main(int(sys.argv[1]),int(sys.argv[2]))", "main(int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4])")
Path('tools/test_combi_replacement.py').write_text(s)
