"""Playable Isolated Island opening, all five original camera-bound sections."""
import json,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];REF=ROOT.parent/'chaotix-master'
TIMES=('morning','day','sunset','night')
KINDS=(0xF4,0xFC,0x1D8,0x98,0x9C,0x100,0x1E0)
NAMES=('Lead pressure switch','Partner pressure switch','Linked shutter','Partner recall anchor','Breakable platform','Linked elevator','Elevator pressure switch')
UNIQUE={k:0x60+i for i,k in enumerate(KINDS)}
def source(section):
 return list(struct.iter_unpack('>4H',(REF/f'src/stages/isolated_island/Objects (Intro, {section}).bin').read_bytes()[:-2]))
def placements(section):
 rows=source(section);end=3232 if section==0 else max((x for x,y,k,s in rows if k==0x274 and s==0xA8),default=-1);out=[];omitted=[]
 for x,y,k,s in rows:
  if k in UNIQUE:obj,sub=UNIQUE[k],s&255
  elif k==0x24:obj,sub=0x0E+((s&255)>>4),((s>>8)<<4)|(s&15)
  elif k==0x10C:obj,sub=0x26,{0:10,1:3,2:4,3:5,4:13,5:11,6:12,7:14,8:6}[s&255]
  elif k==0x164:obj,sub=4,s>>8
  elif k==0x1C8:obj,sub=0x0D,0
  elif k==0x274:
   if s!=0xA8 or x!=end:omitted.append((x,y,k,s));continue
   obj,sub=0x2F,s
  else:raise ValueError(('Unmapped opening object',section,hex(k)))
  assert 0<=x<32768 and 0<=y<8192
  out.append((x,y,obj|128,sub))
 assert len(out)<=255
 return b''.join(struct.pack('>HHBB',*p)for p in sorted(out,key=lambda p:p[0]))+bytes.fromhex('ffff00000000'),omitted
def main():
 reports=[]
 for section in range(5):
  blob,omitted=placements(section)
  for time in TIMES:(ROOT/f'objpos/island{section+1}-{time}.bin').write_bytes(blob)
  reports.append(dict(source_section=section,engine_act=section,source_records=len(source(section)),runtime_records=(len(blob)-6)//6,omitted_cinematic_controllers=omitted))
 (ROOT/'levels/island-object-ids.json').write_text(json.dumps({hex(k):v for k,v in UNIQUE.items()},indent=2)+'\n')
 (ROOT/'_inc/Island Object Pointers.asm').write_text('Island_ObjectPointers:\n'+''.join(f' dc.l Island_Obj{k:03X}\n'for k in KINDS))
 (ROOT/'SonLVL INI Files/objIsland.ini').write_text('; Original resident 32X Isolated Island opening objects.\n[04]\nxmlfile=BBZ/Springs.xml\n'+''.join(f'[{UNIQUE[k]:02X}]\nname=Isolated Island {name}\n'for k,name in zip(KINDS,NAMES)))
 folder=ROOT/'exports/Isolated Island';folder.mkdir(exist_ok=True)
 (folder/'object-import.json').write_text(json.dumps(dict(source_intro_zero_and_one_share_layout_but_have_distinct_camera_bounds=True,sections=reports,cinematic_adaptation='Five playable sections; cinematic controllers omitted, each section camera-bound endpoint retains shared results/progression.',switch_adaptation='Either actor may activate a switch; sequential latching preserves solvable solo and CPU-partner routes.',anchor_adaptation='Recall partner to lead; no Chaotix rubber-band physics.'),indent=2)+'\n')
 print(json.dumps(reports))
if __name__=='__main__':main()
