"""Explicit extraction of MM collision sizes, original room moves and gate buttons."""
import json,re,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];REF=ROOT.parent/'chaotix-master'
def main():
 listing=(REF/'out/chaotix.lst').read_text(errors='ignore');rom=(REF/'out/chaotix.32x').read_bytes();asm=(REF/'src/main.asm').read_text()
 def at(name):
  m=re.search(r'^([0-9A-F]{8})[^\n]*\b'+name+':',listing,re.M);assert m,name;a=int(m[1],16);return a-(0x700000 if a>=0x900000 else 0x880000)
 sizes220=struct.unpack_from('>25H',rom,at('word_89B326'));sizes254=struct.unpack_from('>26H',rom,at('unk_89B4B8'));p=at('off_9BF766');trips=[]
 for i in range(8):
  base=p+i*2;q=base+struct.unpack_from('>h',rom,base)[0];raw=rom[q:q+12];trips.append(list(raw))
 choices=re.findall(r'bra\.w\s+(loc_\w+)',asm[asm.index('loc_89B4EC:'):asm.index('loc_89B554:')]);assert len(choices)==26
 actions={'loc_89B554':(5,0,0x200),'loc_89B56A':(0,0,0x100),'loc_89B580':(1,0,-0x200),'loc_89B596':(2,0,-0x200),'loc_89B5AC':(3,0,0x200),'loc_89B5C2':(4,0x400,0),'loc_89B5D8':(6,0,0x200),'loc_89B5EE':(7,-0x400,0)}
 info={'cell_pixels':128,'sizes220':list(sizes220),'sizes254':list(sizes254),'trips':[{'subtype':i*2,'source':r[:2],'size':[r[2]+1,r[3]+1],'delta_cells':[v-256 if v&128 else v for v in r[4:6]],'delta_pixels':list(struct.unpack('>2h',bytes(r[6:10]))),'duration':struct.unpack('>H',bytes(r[10:12]))[0]} for i,r in enumerate(trips)],'hull_actions':[actions[k] for k in choices],'gate_buttons':[[0xE1A,0x600,1],[0x500,0x6DA,2],[0x570,0x200,1],[0x580,0x57,3],[0x594,0x520,1],[0x3A4,0x400,1]]}
 out=ROOT/'exports/Marina Madness';out.mkdir(exist_ok=True);(out/'object-metadata.json').write_text(json.dumps(info,indent=2)+'\n')
 text='; Local original MM dimensions and128px-cell room commands.\nMM_Sizes220:\n'
 text+=''.join(' dc.w '+','.join('$%04X'%v for v in sizes220[i:i+6])+'\n' for i in range(0,25,6))+'MM_Sizes254:\n'
 text+=''.join(' dc.w '+','.join('$%04X'%v for v in sizes254[i:i+6])+'\n' for i in range(0,26,6))+'MM_TripDefs:\n'
 text+=''.join(' dc.b '+','.join('$%02X'%v for v in r)+'\n' for r in trips)+'MM_HullActions:\n'
 text+=''.join(' dc.w %d,%d,%d\n'%actions[k] for k in choices)+'MM_GateButtons:\n'
 text+=''.join(' dc.w %d,%d,%d,0\n'%tuple(r) for r in info['gate_buttons'])+' even\n';(ROOT/'_inc/MM Object Data.asm').write_text(text)
 print('MM original25/26collisionrects,8roomtrips,26hullactions,6buttons')
if __name__=='__main__':main()
