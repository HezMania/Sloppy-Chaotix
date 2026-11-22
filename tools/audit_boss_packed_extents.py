"""Read-only ownership/alignment audit for a frozen packed boss candidate."""
import hashlib,json,os,re,struct
from pathlib import Path
R=Path(__file__).resolve().parents[1]
def main():
 image=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();listing=Path(os.environ['ENGINE_TEST_LISTING']).read_text()
 def symbol(name):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+name+':',listing,re.M)[1],16)
 end,high=symbol('CB_NativeEnd'),symbol('CB_PackedHighStart')
 native_start=symbol('CB_NativeStart')
 assert end<=high and end%2==0 and high%16==0
 assert high-end>=8 and image[end:high]==b'\xff'*(high-end)
 assert image[end-6:end]==struct.pack('>HI',0x4ef9,symbol('CB_Actor'))
 assert int.from_bytes(image[0x3dc:0x3e0],'big')<=0x3f200
 atoms=[]
 for path in('exports/Marina Madness/archive-packing.json','32x/generated/boss-arena-packing.json'):
  atoms.extend(json.loads((R/path).read_text())['atoms'])
 for atom in atoms:
  a,z=atom['start'],atom['end'];alignment=64 if atom['label']=='CB_ArenaRowPairs' else 4 if atom['label'].startswith('CB_Bank_') else 2
  assert a%alignment==0,(atom['label'],'alignment',a,alignment)
  assert 0<=a<z<=len(image) and z-a==atom['bytes']
  assert hashlib.sha256(image[a:z]).hexdigest()==atom['sha256'],atom['label']
  assert z<=native_start or a>=high,(atom['label'],'native code overlap')
 for left,right in zip(sorted(atoms,key=lambda a:a['start']),sorted(atoms,key=lambda a:a['start'])[1:]):
  assert left['end']<=right['start'],('Packed atom overlap',left['label'],right['label'])
 banks=[]
 for atom in atoms:
  if not atom['label'].startswith('CB_Bank_'):continue
  capacity=72768 if atom['label']=='CB_Bank_cttz' else 64576
  used=int.from_bytes(image[atom['start']+28:atom['start']+32],'big')
  assert used==atom['bytes']<=capacity and capacity%4==0
  assert atom['start']+capacity<=len(image)
  banks.append(dict(label=atom['label'],source=atom['start'],packed_protected_bytes=used,resident_copy_bytes=capacity,
   copied_uninitialized_scratch_bytes=capacity-used,contract='Trailing copied ROM bytes are not source artwork/code; runtime cache ownership overwrites every decoded byte before any hit may read it.'))
 for count in range(129):
  even=(count+1)&~1;words=(even*3+3)&~3
  assert words%4==0 and 0x64+words*2<=0x368<0x400
 report=dict(passed=True,rom_sha256=hashlib.sha256(image).hexdigest(),native_end=end,native_high=high,native_prefetch_padding=high-end,
  last_native_instruction='JMP absolute long to CB_Actor; no fallthrough into padding',atom_count=len(atoms),all_atom_bytes_and_nonoverlap=True,
  native_word_alignment=2,high_actual_alignment=16,row_pair_alignment=64,bank_source_long_alignment=4,
  fifo_count_cases=129,sealed_pose_prefix_limit=0x368,md_stream_start=0x400,
  banks=banks,shared_payload_limit_3f200_preserved=True,performance_acceptance=False)
 p=R/'TEMPfolder/boss-packed-extents-audit.json';p.write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
if __name__=='__main__':main()

