"""Forced352-block BBZ redraw: original physical output vs owned replay.

Save/load isolates correctness branches; no timing or gameplay-speed claim.
"""
import ctypes as C,hashlib,json,os,traceback
from pathlib import Path
import test_spring2 as f
import test_level_entry as entry
from test_boss_md_capture import chunks,first_differences
R=Path(__file__).resolve().parents[1]
def main():
 original_entry=entry.enter_stage
 entry.enter_stage=lambda c,stage,*args,**kw:original_entry(c,0x204,encounter=2)
 try:n=f.Native('auto',executor_address=0xa600)
 finally:entry.enter_stage=original_entry
 c=n.c;c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buffer=C.create_string_buffer(size)
 c.dll.retro_unserialize.argtypes=[C.c_void_p,C.c_size_t];c.dll.retro_unserialize.restype=C.c_bool
 def save():assert c.dll.retro_serialize(buffer,size);return bytes(buffer.raw)
 def restore(raw):assert c.dll.retro_unserialize(C.create_string_buffer(raw),len(raw))
 def hardware():
  d=chunks(save());return {3:d[3],5:d[5],6:d[6],8:d[8][:32]}
 c.byte(0x7d7e,1);c.word(0x7d1e,0);c.word(0x7d00,0)
 redraw=f.address('v_bbz_redraw')&65535;cam=f.address('v_bbz_redraw_camera')&65535
 n.long(cam,n.readlong(0xf700));n.long(cam+4,n.readlong(0xf704));base=save();batches=0
 for flip in range(4):
  restore(base)
  for a in range(0,0x3c00,2):c.word(a,c.word(a)^((flip&1)*0x400+(bool(flip&2))*0x800))
  c.word(redraw,352)
  for batch in range(44):
   c.word(0x7d00,0);initial=save();before=hardware()
   ref=n.call('BBZZ_Redraw');refsr=n.sr;expected=hardware();remaining=c.word(redraw)
   restore(initial);n.call('BP_MD_Begin',a0=0x3c00)
   got=n.call('BBZZ_Redraw');assert got==ref and n.sr==refsr,('Redraw ABI',flip,batch)
   assert c.word(redraw)==remaining==352-(batch+1)*8
   after=hardware()
   for k in before:assert before[k]==after[k],('Early physical write',flip,batch,k,first_differences(before[k],after[k]))
   n.call('BP_MD_End');assert c.word(0x7d18)==0 and c.word(0x3c0c)==0x400+8*24
   # Direct DrawBlock leaves prior DMA registers untouched. Model that prior
   # transaction's final literals, as the full producer's palette DMA does.
   regs=before[8];c.word(0x3c0e,regs[21]|regs[22]<<8);c.word(0x3c10,regs[23]);c.word(0x3c12,1)
   n.call('BP_MD_Replay',a0=0x3c00);actual=hardware()
   for k in expected:assert expected[k]==actual[k],('Replay hardware',flip,batch,k,first_differences(expected[k],actual[k]))
   batches+=1
  assert c.word(redraw)==0
 report=dict(passed=True,rom_sha256=hashlib.sha256(n.image).hexdigest(),global_flip_variants=4,blocks_per_variant=352,
  controlled_redraw_batches=batches,owned_rows=352*4*2,all_VRAM_CRAM_VSRAM_and32_registers_exact=True,
  no_hardware_writes_before_replay=True,all_GPR_full_SR_and_redraw_counter_exact=True,
  source_chunks_test_only_flip_toggles=True,state_saves_for_correctness_only=True,performance_acceptance=False)
 (R/'TEMPfolder/test-bbz-redraw-hardware-capture.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();os._exit(0)
 except BaseException:traceback.print_exc();os._exit(1)
