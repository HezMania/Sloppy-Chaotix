import os,sys
from pathlib import Path
sys.path.insert(0,'tools')
for k in ['ENGINE_TEST_ROM','SPRING_TEST_ROM']:os.environ[k]=str(Path('TEMPfolder/knuckles-b.32x').resolve())
os.environ['ENGINE_TEST_LISTING']=str(Path('TEMPfolder/knuckles-b.lst').resolve())
from test_spring2 import Native,P
from test_32x_sonic import address
n=Native('U');c=n.c;c.word(0xff84,4);n.actor(P,1000,400,0,-100,True,True);c.byte(P+0x40,1)
press=address('v_jpadpress2')&65535;hold=address('v_jpadhold2')&65535
c.byte(press,0x20);c.byte(hold,0x20)
r=n.call('Knuckles_Physics',a0=P);print('glide',c.byte(0xf538),c.word(P+0x18),c.word(P+0x1a),c.byte(P+0x1e),r[0])
c.byte(press,0);n.call('Knuckles_Physics',a0=P);print('continue',c.byte(0xf538),c.word(P+0x1c))
c.byte(hold,0);n.call('Knuckles_Physics',a0=P);print('release',c.byte(0xf538),c.word(P+0x18),c.word(P+0x1a),c.byte(P+0x1e))
