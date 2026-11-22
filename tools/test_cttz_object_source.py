"""Independent CTTZ placement, source bytecode and S3K metadata contract."""
import hashlib,json,re,struct
from pathlib import Path
from import_cttz_objects import ROOT,REF,TIMES,KINDS,UNIQUE
from audit_cttz import ROM,addr

def main():
 total=0;variants=[]
 for stage in range(1,6):
  lamp_points=sorted({(x,y)for time in TIMES for x,y,k,s in struct.iter_unpack('>4H',(REF/f'src/stages/techno_tower/Objects ({stage}, {time}).bin').read_bytes()[:-2])if k==0x30})
  for time in TIMES:
   original=list(struct.iter_unpack('>4H',(REF/f'src/stages/techno_tower/Objects ({stage}, {time}).bin').read_bytes()[:-2]));raw=(ROOT/f'objpos/cttz{stage}-{time.lower()}.bin').read_bytes();converted=list(struct.iter_unpack('>HHBB',raw[:-6]));assert raw[-6:]==bytes.fromhex('ffff00000000')
   assert len(original)==len(converted)<=255
   ordered=sorted(enumerate(original),key=lambda entry:entry[1][0])
   for(index,(x,y,kind,sub)),(nx,ny,obj,ns)in zip(ordered,converted):
    assert(nx,ny&0x1fff)==(x,y),('Source point/13-bitY changed',stage,time,index)
    if kind in UNIQUE:assert obj&127==UNIQUE[kind]and ns==sub&255,('Unique source identity',stage,time,index)
    elif kind==0x30:assert obj&127==0x79 and ns==lamp_points.index((x,y))+1
    elif kind==0x24:assert obj&127==14+((sub&255)>>4)and ns==((sub>>8)<<4)|(sub&15)
    elif kind==0x164:assert obj&127==4 and ns==sub>>8
    elif kind==0x10c:assert obj&127==0x26
    elif kind in(0x54,0x58,0x5c):assert obj&127==0x36
    elif kind in(0x1c8,0x274):assert obj&127==(0xD if kind==0x1c8 else 0x2f)
    else:raise AssertionError(('Unmapped original',kind))
   total+=len(original);variants.append(dict(stage=stage,time=time,placements=len(original),stable_source_ties=True))
 # The source fixed-code area and banked asset area have different mappings.
 for file in(ROOT/'misc').glob('CTTZ *.bin'):
  part=file.stem.split()[-1]
  label='word_8F575C'if part=='Sine'else'unk_'+part
  p=addr(label)-(0x180000 if int(label.split('_')[-1],16)<0x900000 else 0)
  assert file.read_bytes()==ROM[p:p+file.stat().st_size],('Source ROM data mismatch',file)
 sine=struct.unpack('>320h',(ROOT/'misc/CTTZ Sine.bin').read_bytes());assert sine[0]==0 and sine[64]==0x4000 and sine[192]==-0x4000 and sine[256:]==sine[:64]
 asm=(ROOT/'_inc/CTTZ Objects.asm').read_text();assert all(f'CTTZ_Obj{k:03X}:'in asm for k in KINDS)
 assert not re.search(r'\$(?:28|29|2A|2B|2C|2D|46|47|48|49)\(a0\)',asm), 'Private fields alias shared S3K metadata'
 assert total==2647
 report=dict(source_rom_sha256=hashlib.sha256(ROM).hexdigest(),source_placements=total,all_twenty_variants=variants,all_eighteen_unique_handlers=True,bonus_entrance_adaptation='S1 checkpoint; bonus stages excluded',source_bytecode_and_14bit_sine_exact=True,shared_s3k_fields_not_used_as_private=True)
 (ROOT/'exports/Chaotix Techno Tower/object-source-contract.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report))
if __name__=='__main__':main()

