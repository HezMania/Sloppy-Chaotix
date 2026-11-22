"""User-selected AA button activation only; no linked-device/timing suite."""
import os,json,hashlib
from pathlib import Path
from test_spring2 import Native,P,Q,O,address
R=Path(__file__).resolve().parents[1];n=Native('auto');c=n.c;parent=O+74;rows=[]
def fixture(mode,kind,rolling,x,y):
 c.word(0xff84,mode);c.word(0xfe08,0);c.word(0xf700,840);c.word(0xf704,688)
 n.actor(P,x,y,rolling=rolling,airborne=kind==1);n.actor(Q,1400,1100)
 n.blank(O);n.blank(parent);n.long(parent,address('AA_Obj004'));c.byte(parent+5,2)
 n.long(O,address('AA_Button'));n.long(O+0x40,0xffff0000+parent);c.word(O+16,1000);c.word(O+20,800);c.byte(O+0x2c,kind)
 # Initialize away from the actor, then place the actor at the chosen contact.
 c.word(P+16,1400);c.word(P+20,1100);n.call('AA_Button');c.word(P+16,x);c.word(P+20,y)
 c.word(address('v_mars_objectcount')&65535,0)
def pressed():return bool(c.byte(O+0x3c))
for mode,name in ((0,'Sonic'),(2,'Tails'),(4,'Knuckles')):
 for rolling in (False,True):
  h=14 if rolling else 19
  for kind in range(4):
   vertical=kind<2;sign=-1 if kind in(0,3)else 1;extent=(6+h+1)if vertical else 17
   for across in ((-25,0,25)if vertical else(-h,0,h)):
    x,y=(1000+across,800+sign*extent)if vertical else(1000+sign*extent,800+across)
    fixture(mode,kind,rolling,x,y);n.call('AA_Button');assert pressed(),('Missed front contact',name,rolling,kind,across,x,y)
    rows.append(dict(character=name,rolling=rolling,direction=kind,case='front contact',offset=across))
   x,y=(1000,800-sign*extent)if vertical else(1000-sign*extent,800)
   fixture(mode,kind,rolling,x,y);n.call('AA_Button');assert not pressed(),('Wrong side activated',name,rolling,kind)
   rows.append(dict(character=name,rolling=rolling,direction=kind,case='wrong side rejected'))
   x,y=(1000,800+sign*(extent+3))if vertical else(1000+sign*(extent+3),800)
   fixture(mode,kind,rolling,x,y);n.call('AA_Button');assert not pressed(),('Distant actor activated',name,rolling,kind)
   rows.append(dict(character=name,rolling=rolling,direction=kind,case='outside rejected'))
   fixture(mode,kind,rolling,x,y)
   for update in range(24):
    c.word(P+0x18,(-sign*0x40)&65535 if not vertical else 0);c.word(P+0x1a,(-sign*0x40)&65535 if vertical else 0)
    n.call('SpeedToPos',a0=P);n.call('AA_Button')
    if pressed():break
   assert pressed(),('Slow approach blocked',name,rolling,kind,c.word(P+16),c.word(P+20))
   rows.append(dict(character=name,rolling=rolling,direction=kind,case='quarter-pixel approach',updates=update+1))
r=dict(rom_sha256=hashlib.sha256(Path(os.environ['ENGINE_TEST_ROM']).read_bytes()).hexdigest(),selected_test='Button activation only',region='NTSC',cases=rows,actual_button_and_solid_routines=True,linked_devices_partner_and_timing_not_run=True)
(R/'32x/generated/test-aa-button-activation.json').write_text(json.dumps(r,indent=2)+'\n');print('PASS',len(rows),'button activation cases',r['rom_sha256'])
