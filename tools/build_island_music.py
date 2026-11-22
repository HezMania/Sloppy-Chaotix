"""Build the original opening score with the selected S3K/S1/S2 percussion driver."""
import json
from pathlib import Path
from build_aa_music import song
ROOT=Path(__file__).resolve().parents[1]
def main():
 report=song(ROOT/'sound/s3k/music/Island Door Into Summer Source.asm','DoorIntoSummer',0x8D,6,zone='Island')
 report['arrangement']='Preserve bass, both lead lines and FM4/FM5 harmonies; FM6 additional lower chord voice omitted to reserve sixth hardwareFM channel for S1/S2 DAC percussion.'
 report['psg_envelopes']='Original0C/02 mapped to existing residentS3K36/31; no added driverRAM.'
 (ROOT/'sound/s3k/generated/island-music-report.json').write_text(json.dumps(report,indent=2)+'\n');print('Island DoorIntoSummer:',report['dac_loop_ticks'],'DACticks;',report['dac_patterns'],'patterns')
if __name__=='__main__':main()
