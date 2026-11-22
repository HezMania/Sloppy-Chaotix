"""Adapt Chaotix Soda Pop and retain Mechanical Dance using the existing S1/S2 DAC percussion bank."""
import json
from pathlib import Path
from build_aa_music import song
ROOT=Path(__file__).resolve().parents[1]
def main():
 report=song(ROOT/'sound/s3k/music/Egg Mechanical Dance Source.asm','MechanicalDance',0x9A,6,zone='Egg')
 retained=report
 report=song(ROOT/'sound/s3k/music/Egg Soda Pop Source.asm','SodaPop',0x9C,6,zone='Egg')
 report['retained_track']=dict(slot='0x9a',song='Mechanical Dance',source=retained['source'])
 report['arrangement']='Original FM1..5 and PSG1..3; sixth FM harmony omitted for the existing S1/S2 DAC percussion channel.'
 (ROOT/'sound/s3k/generated/egg-music-report.json').write_text(json.dumps(report,indent=2)+'\n')
 print('Egg Barrier: original Soda Pop; Mechanical Dance retained in $9A, S1/S2 DAC percussion')
if __name__=='__main__':main()
