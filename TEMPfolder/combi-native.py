import sys,os
from pathlib import Path
sys.path.insert(0,'tools')
os.environ['ENGINE_TEST_ROM']=str(Path('TEMPfolder/combi-catcher-wip.32x').resolve());os.environ['ENGINE_TEST_LISTING']=str(Path('TEMPfolder/combi-catcher-wip.lst').resolve())
from test_spring2 import Native,Q
n=Native('auto');c=n.c;c.byte(0xfff6,3);n.blank(Q);n.long(Q,123);print('before',c.byte(Q+44));n.call('Combi_InitParty');print('init',c.byte(Q+44));n.call('Combi_Follower',a0=Q);print('follower',c.byte(Q+44),c.byte(Q+5),hex(n.readlong(Q)),flush=True);os._exit(0)
