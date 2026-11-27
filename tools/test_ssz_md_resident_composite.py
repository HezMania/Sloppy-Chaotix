"""Inspect the captured live hybrid frame against retail MD art and mappings.

Verifies hardware inputs (VRAM/SAT/CRAM/32X through bit), not emulator timing.
The snapshot is produced by the unmodified-rendering guided fight observer.
"""
import hashlib,json,os,struct,sys
from pathlib import Path
from build_32x_sonic import nemesis
from test_32x_sonic import address
R=Path(__file__).resolve().parents[1]
def swap(b):
 d=bytearray(len(b));d[::2]=b[1::2];d[1::2]=b[::2];return d
def main():
 image=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();sha=hashlib.sha256(image).hexdigest()
 folder=R/'32x/generated/ssz-depth-fight-visual'/sha[:8]
 report=json.loads((folder/'report.json').read_text());assert report['rom_sha256']==sha
 raw=(folder/'hybrid-body-state.state').read_bytes();p=12;cs={}
 while p+5<len(raw):
  k,n=struct.unpack_from('<BI',raw,p);p+=5
  if not n:break
  cs[k]=raw[p:p+n];p+=n
 ram=swap(cs[2]);vram=swap(cs[3]);sdram=swap(cs[36]);fb=swap(cs[37]);clut=struct.unpack('<256H',cs[38]);cram=struct.unpack('<64H',cs[5])
 retail=(R.parent/'chaotix-master/out/chaotix.32x').read_bytes();art=bytes(nemesis(retail[0x2d2388:]));tilebase=address('CB_SSZ_BossArtTile')
 assert tilebase==436 and len(art)==176*32
 assert vram[tilebase*32:(tilebase+176)*32]==art,'Live MD atlas differs from retail Nemesis art'
 actors=[a for a in range(0xd940,0xf500,74)if int.from_bytes(ram[a:a+4],'big')==address('CB_Actor')and ram[a+8+0x24]==4]
 assert len(actors)==1,actors
 a=actors[0]+8
 word=lambda at:int.from_bytes(ram[at:at+2],'big')
 wx,wy,cx,cy=(word(at)for at in(a+8,a+12,0xf700,0xf704))
 parts=[];p=0x2d22da
 while True:
  y,t,x=struct.unpack_from('>HHH',retail,p);p+=6;parts.append((y,t,x))
  if x&0x8000:break
 sat=(cs[8][5]&127)*512;first=None
 for i in range(80-len(parts)+1):
  if struct.unpack_from('>H',vram,sat+i*8+4)[0]&2047==tilebase+parts[0][1]&2047:first=i;break
 assert first is not None,'No live machinery SAT span'
 animated=[a+8 for a in range(0xd940,0xf500,74)if int.from_bytes(ram[a:a+4],'big')==address('CB_Actor')and ram[a+8+0x24]==14]
 assert len(animated)==1,animated
 aa=animated[0];ap=int.from_bytes(ram[aa+16:aa+20],'big')
 # Native simulation may already have selected the next animation frame while
 # the frame-owned MD snapshot is on screen. Match the actual SAT against all
 # six immutable original mappings, not the newer live pointer.
 native_source=next((v for v in (0x9d2294,0x9d229a,0x9d22a0,0x9d22b6,0x9d22c2,0x9d22ce)if ap==address('CB_unk_'+f'{v:X}')),None)
 assert native_source is not None,('Unknown live shutter mapping',hex(ap))
 matches=[]
 for source in (0x9d2294,0x9d229a,0x9d22a0,0x9d22b6,0x9d22c2,0x9d22ce):
  animated_parts=[];p=source-0x700000
  while True:
   y,t,x=struct.unpack_from('>HHH',retail,p);p+=6;animated_parts.append((y,t,x))
   if x&0x8000:break
  if first!=len(animated_parts):continue
  expected=b''
  for i,(y,t,x)in enumerate(animated_parts):
   sx=(x+word(aa+8)-cx+128)&511;sy=(y+word(aa+12)-cy+128)&1023
   expected+=struct.pack('>HBBHH',sy,(y>>12)&15,i+1,(t+tilebase)|(word(aa+0x20)&0xf800)|0x8000,sx or 1)
  if vram[sat:sat+len(expected)]==expected:matches.append((source,animated_parts))
 assert len(matches)==1,('Actual frame-owned shutter mapping',matches,first)
 source,animated_parts=matches[0]
 opaque=0;mask_overlap=0;mask=int(json.loads((R/'32x/generated/boss-ssz-render-source.json').read_text())['source_color_map']['121'])
 assert clut[mask]==0x1ca3,('Original mask RGB/normalized priority',hex(clut[mask]))
 display=(struct.unpack_from('<H',cs[32],0x4a)[0]&1)*131072
 for i,(y,t,x)in enumerate(parts):
  py=(y+wy-cy+128)&1023;px=(x+wx-cx+128)&511;px=px or 1
  expected=struct.pack('>HBBHH',py,(y>>12)&15,first+i+1,(t+tilebase)|(word(a+0x20)&0xf800)|0x8000,px)
  assert vram[sat+(first+i)*8:sat+(first+i+1)*8]==expected,('Live SAT retail mapping',i)
  size=(y>>12)&15;w=((size>>2)+1)*8;h=((size&3)+1)*8
  for yy in range(h):
   for xx in range(w):
    tile=t+(xx//8)*(h//8)+yy//8;byte=art[tile*32+(yy&7)*4+(xx&7)//2];color=(byte>>4)if not xx&1 else(byte&15)
    if not color:continue
    opaque+=1;sx=px-128+xx;sy=py-128+yy
    if 0<=sx<320 and 0<=sy<224:
     line=struct.unpack_from('>H',fb,display+sy*2)[0]*2
     mask_overlap+=fb[display+line+sx]==mask
 original=struct.unpack('>64H',(R/'artunc/Chaotix Boss Arenas/SSZ Palette.bin').read_bytes())
 assert cram[:7]==original[:7]and cram[14:16]==original[14:16],'Native immutable machinery palette'
 assert sorted(cram[7:9])==sorted((0xe,0xcc))and sorted(cram[9:11])==sorted((0xe0,0xe))and sorted(cram[11:14])==sorted((0xcc,0x8e,0xe8)),'Original machinery palette cycle'
 assert opaque>1000 and mask_overlap>200,('Missing original MD/32X overlap',opaque,mask_overlap)
 result=dict(passed=True,rom_sha256=sha,retail_atlas_bytes=len(art),live_VRAM_byte_exact=True,retail_SAT_pieces=len(parts),animated_SAT_pieces=len(animated_parts),animated_before_fixed=True,animated_source_mapping=hex(source),newer_native_mapping=hex(native_source),first_hardware_SAT_entry=first,source_opaque_MD_pixels=opaque,live_MD_pixels_under_32X_reveal_mask=mask_overlap,original_MD_CRAM_cycle=True,mask_RGB555_0x1CA3=True,mask_priority_MD_reveal=True,scope='Live hardware-input/composition ownership proof from guided-fight snapshot; no NTSC or analog hardware timing assertion.')
 (folder/'hardware-composite-proof.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
if __name__=='__main__':main()
