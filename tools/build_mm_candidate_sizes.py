"""Derive MM broad-phase width constants from the shared collision-size table."""
import re,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
 text=(ROOT/'_incObj/sub ReactToItem.asm').read_text().split('React_CollisionSizes:',1)[1].split('        even',1)[0];values=[]
 for line in text.splitlines():
  m=re.search(r'dc.b\s+([^;]+)',line,re.I)
  if m:values.extend(int(v.strip().replace('$','0x'),0) for v in m[1].split(','))
 assert len(values)%2==0 and 0<len(values)<=126
 count=len(values)//2
 (ROOT/'artunc/MM Candidate Widths.bin').write_bytes(struct.pack('>'+str(count)+'H',*(v+40 for v in values[::2])))
 (ROOT/'_inc/MM Candidate Flags.asm').write_text(f'; Generated from the shared collision-size table.\nMM_CollisionShapeCount: equ {count}\nMM_CandidateSizesCached: equ {int(count<=42)}\nMM_RingCandidateWidth: equ {values[12]+40}\nMM_RingCandidateHeight: equ {values[13]}\n')
if __name__=='__main__':main()
