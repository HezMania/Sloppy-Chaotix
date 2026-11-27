"""Audit live catcher copies and embedded water pointer in the built ROM."""
import argparse,hashlib,json,struct
from pathlib import Path
from rv0_assets import syms

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--rom',type=Path,required=True);ap.add_argument('--listing',type=Path,required=True);ap.add_argument('--output',type=Path,required=True);a=ap.parse_args()
 image=a.rom.read_bytes();labels=syms(a.listing.read_text(errors='replace'))
 def physical(value):return value-0x880000 if 0x880000<=value<0x900000 else value
 rows=[]
 for name in('CombiNormalBankList','CombiSonicBankList','CombiKnucklesBankList','CombiNormalKnucklesBankList'):
  at=physical(labels[name]);copies=[]
  for n in range(64):
   dest,source,count=struct.unpack_from('>3I',image,at+n*12)
   if (dest,source,count)==(0,0,0):break
   assert count>0 and 0x06000000<=dest and dest+count*4<=0x06040000,(name,n,hex(dest),count)
   assert 0x02000000<=source and source+count*4<=0x02400000,('Invalid SH2 ROM copy source',name,n,hex(source),count)
   copies.append(dict(destination=dest,source=source,longwords=count))
  else:raise AssertionError(('Missing copy-list terminator',name))
  rows.append(dict(name=name,copies=copies))
 at=physical(labels['CombiWaterPointerValue']);pointer=struct.unpack_from('>I',image,at)[0]
 expected=physical(labels['Combi_CloneWater'])+0x02000000
 assert pointer==expected and 0x02000000<=pointer<0x02400000,(hex(pointer),hex(expected))
 checksum=sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535
 assert checksum==struct.unpack_from('>H',image,0x18e)[0]
 report=dict(passed=True,sha256=hashlib.sha256(image).hexdigest(),checksum=checksum,copy_lists=rows,embedded_water_pointer=pointer,gameplay_and_performance_not_established=True)
 a.output.write_text(json.dumps(report,indent=2));print('PASS',report['sha256'],sum(len(r['copies'])for r in rows),'copy records')

if __name__=='__main__':main()
