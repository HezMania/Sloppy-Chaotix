"""Lossless source6-byte World SAT maps in existing Sonic1 mapping format."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def signed(v,bits):return v-(1<<bits)if v&(1<<(bits-1))else v
def main():
 data=json.loads((ROOT/'artunc/World Scenery/native-decoration-runtime.json').read_text());text=['; Source-world MD pieces, absolute packed patterns; original palette/priority lives in obGfx.'];metadata=[]
 for i,m in enumerate(data['maps']):
  pieces=[];bottom=-4096
  for yword,tile,xword in m['pieces']:
   size=yword>>12;y=signed(yword&4095,12);x=signed(xword&32767,15);bottom=max(bottom,y+((size&3)+1)*8-1);pieces.append((y,size,tile,x))
  bias=max(0,bottom-127);assert all(-128<=y-bias<=127 and-128<=x<=127 for y,s,t,x in pieces)
  key=m['source'][4:];label='World_Native_'+key
  text.extend([f'World_MD_{key}: equ {i}',label+':',f' dc.w @frame-{label}',f'@frame:dc.b {len(pieces)}'])
  for y,size,tile,x in pieces:text.append(f' dc.b ${(y-bias)&255:02X},${size:02X},${tile>>8:02X},${tile&255:02X},${x&255:02X}')
  text.append(' even');metadata.append(dict(source=m['source'],label=label,index=i,origin_y_bias=bias,source_pieces=len(pieces),absolute_tile_patterns=True))
 text.append('World_MD_Mappings:')
 for m in metadata:text.append(' dc.l '+m['label'])
 text.append('World_MD_YBias:')
 for m in metadata:text.append(' dc.w '+str(m['origin_y_bias']))
 (ROOT/'_inc/World S1 Native Maps.asm').write_text('\n'.join(text)+'\n')
 (ROOT/'artunc/World Scenery/native-s1-maps.json').write_text(json.dumps(metadata,indent=2)+'\n');print('World MD mappings:',len(metadata),'source pieces',sum(m['source_pieces']for m in metadata))
if __name__=='__main__':main()
