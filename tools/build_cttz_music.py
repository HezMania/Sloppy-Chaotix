"""Build original Techno Tower Electoria with S1/S2 DAC percussion."""
import json
from pathlib import Path
from build_aa_music import song
ROOT=Path(__file__).resolve().parents[1]
def main():
 report=song(ROOT/'sound/s3k/music/CTTZ Electoria Source.asm','Electoria',0x8B,5,zone='CTTZ')
 report['arrangement']='Preserve FM1 bass, FM2 lead, FM3/FM4 harmony and independent FM6 offbeat part. The additional lower FM5 harmony is omitted to reserve the sixth FM channel for S1/S2 DAC percussion.'
 report['psg_envelopes']='Original Chaotix envelopes mapped to existing S3K resident IDs; no new driver RAM.'
 (ROOT/'sound/s3k/generated/cttz-music-report.json').write_text(json.dumps(report,indent=2)+'\n')
 print('CTTZ Electoria:',report['dac_loop_ticks'],'DAC ticks;',report['dac_patterns'],'patterns')
if __name__=='__main__':main()
