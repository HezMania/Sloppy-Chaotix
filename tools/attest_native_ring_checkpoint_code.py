"""Carry native proofs only when every exercised function/data span is byte-identical."""
import hashlib,json,re,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main(final=76):
 old=ROOT/'TEMPfolder/mm-release73.32x';new=ROOT/f'TEMPfolder/mm-release{final}.32x';before=old.read_bytes();after=new.read_bytes()
 def labels(path):
  result={}
  for m in re.finditer(r'^([0-9A-F]{8})[^\n]*?\b([A-Za-z_][A-Za-z0-9_]*):',path.read_text(),re.M):result.setdefault(m[2],int(m[1],16))
  return result
 a=labels(old.with_suffix('.lst'));b=labels(new.with_suffix('.lst'))
 spans=[('RingLoss module and launch tables','RingLoss','Ani_Ring'),('Generic queue','Mars_QueueObject','Mars_SendObjects'),('Lost-ring fixed queue','Mars_QueueLostRing','Mars_QueueRing'),('Shared visible pose writer','Mars_QueueVisiblePose','Mars_SmallPose_hidden'),('Checkpoint model and specialized lifetime queue','Mars_CheckpointModel','Mars_AnimationPoses'),('Native checkpoint activation/store/retry','Lamppost','Map_Lamp'),('Room transfer and standing release','MM_Obj234','MM_TripStartTravel'),('MM release ownership helper','MM_ReleaseTripStanding','MM_TripStartTravel'),('Mutable room layout copy','MM_CommitTripLayout','MM_SaveCheckpointState')]
 rows=[]
 for title,start,end in spans:
  x=before[a[start]:a[end]];y=after[b[start]:b[end]];assert x and x==y,(title,start,end,a[start],b[start],len(x),len(y));rows.append(dict(name=title,start_symbol=start,end_symbol=end,baseline_start=a[start],final_start=b[start],length=len(x),sha256=hashlib.sha256(x).hexdigest(),byte_identical=True))
 # The complete native prefix also proves all called helpers and tables.
 # Header3DC is only the SH2 payload length, not executable native gameplay.
 prefix=[]
 for start,end in((0x200,0x3dc),(0x3e0,0x80000),(0x800,0x80000)):
  assert before[start:end]==after[start:end],('Native prefix changed',start,end)
  prefix.append(dict(start=start,end=end,sha256=hashlib.sha256(before[start:end]).hexdigest(),byte_identical=True))
 prior=json.loads((ROOT/'32x/generated/test-native-ring-checkpoint-attestation73.json').read_text());assert prior['rom_sha256']==hashlib.sha256(before).hexdigest()
 report=dict(final_rom=str(new.resolve()),final_sha256=hashlib.sha256(after).hexdigest(),baseline73_sha256=prior['rom_sha256'],all_exercised_native_functions_byte_identical=True,spans=rows,native_prefix_spans=prefix,excluded_nonexecuting_header_field=dict(start=0x3dc,end=0x3e0,meaning='SH2 payload byte length'),carried_native_comparison_cases=prior['native_comparison_cases'],baseline_proof=str((ROOT/'32x/generated/test-native-ring-checkpoint-attestation73.json').resolve()))
 (ROOT/f'32x/generated/test-native-ring-checkpoint-code-attestation{final}.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report))
if __name__=='__main__':main(int(sys.argv[1])if len(sys.argv)>1 else 76)
