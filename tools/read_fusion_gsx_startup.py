"""Decode the documented GST portion of Fusion GSX; no guessed extension IO.

Format reference: https://github.com/libretro/blastem/blob/libretro/gst.c
Fusion32X extension bytes are retained as unverified raw data, not labeled MMIO.
"""
import hashlib,json,struct,sys
from pathlib import Path
p=Path(sys.argv[1]);b=p.read_bytes();assert b[:3]==b'GST' and len(b)>=0x22478
r=b[0x2478:0x12478]
def w(a):return struct.unpack_from('>H',r,a)[0]
def l(a):return struct.unpack_from('>I',r,a)[0]
regs=struct.unpack_from('<16I',b,0x80);pc=struct.unpack_from('<I',b,0xc8)[0];sr=struct.unpack_from('<H',b,0xd0)[0];sp=regs[15]&65535
report=dict(file=str(p),sha256=hashlib.sha256(b).hexdigest(),format_reference='https://github.com/libretro/blastem/blob/libretro/gst.c',documented_GST_RAM_offset='0x2478',native_PC=hex(pc),native_SR=hex(sr),D=[hex(x)for x in regs[:8]],A=[hex(x)for x in regs[8:]],stack_from_SP=r[sp:sp+32].hex(),stage=hex(w(0xfe10)),game_mode=r[0xf600],encounter=r[0xff8d],owner=hex(w(0xf5aa)),cold_phase=r[0xf5af],mode_request=w(0x7b80),mode=w(0x7b82),epoch=w(0x7b84),transport=hex(w(0x7bce)),fault=hex(w(0x7bac)),fifo_phase=w(0x7be6),fifo_slot=hex(l(0x7bdc)),fifo_cursor=w(0x7be0),main_enabled=r[0x7d79],main_progress=r[0x7d78],native_updates=w(0xfe04),v_mars_seq=hex(w(0xf58e)),v_mars_ack=hex(w(0xf584)),captured=l(0x7bb0),presented=l(0x7bb4),standard_GST_only=True,MMIO_and_SH2_extension_unverified=True,extension_prefix=b[0x22478:0x22500].hex())
# Independently locate SDRAM by matching several immutable shared code ranges.
rom=Path('TEMPfolder/bbz-partner-experimental-menu.32x').read_bytes()
base=b.find(rom[0xa0000:0xa0020])
assert base>=0 and all(b[base+i:base+i+32]==rom[0xa0000+i:0xa0000+i+32]for i in(0x500,0x88e,0x1000,0x2000)), 'SDRAM provenance mismatch'
sdram=b[base:base+0x40000];assert len(sdram)==0x40000
report.update(verified_SDRAM_file_base=hex(base),verified_SDRAM_big_endian=True,QueuedFrame=hex(struct.unpack_from('>I',sdram,0x2610)[0]),ObjectWorkerStatus=hex(struct.unpack_from('>I',sdram,0x2e2f8)[0]))
p.with_suffix('.sdram').write_bytes(sdram)
# The consumed COMM vector can be uniquely cross-located from the actual
# captured PackedFrame plus the sole4000 consumed-bit change. This is a
# content-based identity check, not a guessed32X extension struct offset.
packet=bytearray(sdram[0x2600:0x2610]);packet[8]|=0x40
hits=[];start=0
while True:
 at=b.find(packet,start)
 if at<0:break
 hits.append(at);start=at+1
if len(hits)==1 and hits[0]>=base+0x40000:
 report.update(content_verified_consumed_COMM_file_offset=hex(hits[0]),content_verified_COMM=[hex(x)for x in struct.unpack('>8H',packet)])
else:report.update(consumed_COMM_vector_not_currently_present=True)
report.update(RV_and_DMA_register_offsets_not_verified=True)
out=p.with_suffix('.parsed.json');out.write_text(json.dumps(report,indent=2)+'\n');p.with_suffix('.native-ram').write_bytes(r);print(json.dumps(report,indent=2))
