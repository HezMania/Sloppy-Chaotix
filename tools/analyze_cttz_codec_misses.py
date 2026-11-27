"""Read-only original-stream token census weighted by actual decode-entry hits."""
import argparse,collections,hashlib,json,re,struct
from pathlib import Path
R=Path(__file__).resolve().parents[1]

def main():
 p=argparse.ArgumentParser();p.add_argument('rom',type=Path);p.add_argument('traces',type=Path,nargs='+');a=p.parse_args()
 rom=a.rom.read_bytes();sha=hashlib.sha256(rom).hexdigest()
 listing=a.rom.with_suffix('.lst').read_text();at=int(re.search(r'^([0-9A-F]{8})[^\n]*\bCB_Bank_cttz:',listing,re.M)[1],16)
 asset=json.loads((a.rom.with_name(a.rom.stem+'-symbols')/'boss-cttz-render-source.json').read_text())
 bank=rom[at:at+asset['bank_bytes']];rows=[];distribution=collections.Counter()
 for i,(offset,w,h,*_)in enumerate(asset['primitives']):
  flags=struct.unpack_from('>H',bank,asset['primitive_base']+i*16+14)[0]
  source=asset['pixel_base']+offset;codec=bank[source]if flags not in(3,4,5)else None
  row=dict(primitive=i,area=w*h,width=w,height=h,flags=flags,codec=codec)
  distribution['flag'+str(flags)if codec is None else'codec'+str(codec)]+=1
  if codec==1:
   assert w*h%2==0
   palette=bank[source+1:source+17];cursor=source+17;remaining=w*h//2
   counts=collections.Counter();lengths=collections.Counter()
   while remaining:
    token=bank[cursor];cursor+=1;n=(token&127)+1;assert n<=remaining
    literal=bool(token&128);data=bank[cursor:cursor+(n if literal else 1)];cursor+=len(data)
    assert data and len(data)==(n if literal else 1)
    counts['literal_tokens'if literal else'run_tokens']+=1
    counts['literal_pairs'if literal else'run_pairs']+=n
    if not literal:
     lengths[n]+=1
     if palette[data[0]>>4]==0 and palette[data[0]&15]==0:counts['transparent_run_pairs']+=n
    remaining-=n
   assert cursor<=asset['kernel_offsets'][0]
   row.update(counts,run_lengths=dict(lengths),encoded_bytes=cursor-source,palette_values=list(palette),eligible=True)
  rows.append(row)
 traces=[]
 for path in a.traces:
  trace=json.loads(path.read_text());assert trace['base_rom_sha256']==sha
  weighted=collections.Counter();hot=[]
  for event in trace['codec_misses']:
   i=event['primitive'];n=event['misses']
   if i==127:weighted['unmapped_misses']+=n;continue
   row=rows[i];key='codec'+str(row['codec'])
   weighted[key+'_misses']+=n;weighted[key+'_decoded_bytes']+=row['area']*n
   if row['codec']==1:
    for k in('run_tokens','run_pairs','literal_tokens','literal_pairs','transparent_run_pairs'):weighted[k]+=row.get(k,0)*n
    for length,count in row['run_lengths'].items():
     length=int(length);bucket='run1'if length==1 else'run2_7'if length<8 else'run8_31'if length<32 else'run32_128'
     weighted[bucket+'_tokens']+=count*n;weighted[bucket+'_pairs']+=length*count*n
   hot.append(dict(primitive=i,misses=n,area=row['area'],codec=row['codec'],decoded_bytes=row['area']*n))
  hot.sort(key=lambda r:r['decoded_bytes'],reverse=True)
  traces.append(dict(trace=str(path),frames=trace['frames'],busy=trace['busy'],weighted=dict(weighted),hot=hot,
                     allocation=trace['allocation'],serializations_during_window=trace['serializations_during_window']))
 result=dict(rom_sha256=sha,primitive_distribution=dict(distribution),primitives=rows,traces=traces,
             scope='Actual miss counts; immutable original token parsing. Instrumented scheduling, not speed acceptance.')
 out=R/'32x/generated/cttz-palette-rle-census.json';out.write_text(json.dumps(result,indent=2));print(json.dumps(result))
if __name__=='__main__':main()
