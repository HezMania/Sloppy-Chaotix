"""Build the original Marina Madness score for S3K using S1/S2 DAC percussion."""
import json
from pathlib import Path
from build_aa_music import song
ROOT=Path(__file__).resolve().parents[1]
def main():
 report=song(ROOT/'sound/s3k/music/MM Seascape Source.asm','Seascape',0x89,6,zone='MM')
 report['arrangement']='FM6 is the FM2 lead echo delayed2ticks/detuned; preserve five independent FM/harmony parts.'
 report['psg_envelopes']='Existing originalChaotix0C/02, S3K IDs36/31; no added driverRAM.'
 (ROOT/'sound/s3k/generated/mm-music-report.json').write_text(json.dumps(report,indent=2)+'\n');print('MMmusicSeascape:',report['dac_loop_ticks'],'DACticks,',report['dac_patterns'],'patterns;S1/S2drums')
if __name__=='__main__':main()
