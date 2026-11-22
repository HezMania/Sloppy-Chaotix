"""Build four original World Entrance time-of-day scores with S1/S2 drums."""
import json
from pathlib import Path
from build_aa_music import song
ROOT=Path(__file__).resolve().parents[1]
SONGS=[('Walkin',0x94,6),('HyperHyper',0x95,6),('EveningStar',0x96,6),('Moonrise',0x97,6),('ChaoticWorld',0x98,6),('Decision2nd',0x99,6)]
def main():
 reports=[]
 for prefix,slot,omitted in SONGS:
  report=song(ROOT/f'sound/s3k/music/World {prefix} Source.asm',prefix,slot,omitted,zone='World')
  generated=ROOT/f'sound/s3k/music/Mus{slot:02X} - World.asm'
  generated.write_text(generated.read_text().replace(prefix+'_','World'+prefix+'_'))
  report['arrangement']='Original FM1..5 and PSG1..3 retained; sixth FM harmony omitted for S1/S2 DAC percussion.';reports.append(report)
 report=song(ROOT/'sound/s3k/music/Combi NiceMeetingYou Source.asm','NiceMeetingYou',0x9B,6,zone='Combi')
 report['arrangement']='Original FM1..5 and PSG1..3; sixth FM part omitted for existing S1/S2 DAC percussion.'
 reports.append(report)
 (ROOT/'sound/s3k/generated/world-music-report.json').write_text(json.dumps(reports,indent=2)+'\n');print([(r['slot'],r['dac_loop_ticks'],r['dac_patterns'])for r in reports])
if __name__=='__main__':main()
