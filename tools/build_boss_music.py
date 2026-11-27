"""Convert the remaining retail boss scores into a separate fixed sound bank.

BossMusicROM in sound/s3k/boss-placement.asm is a cartridge placement contract,
not an allocation claim. The native ROM must include the emitted bank there.
"""
import json
from pathlib import Path
from build_aa_music import song, SAMPLES

ROOT = Path(__file__).resolve().parents[1]
SOUND = ROOT / 'sound/s3k'
SONGS = (
    ('Pendulum', 0x9D, 0x1D),
    ('ChildsSong', 0x9E, 0x1E),
    ('SilverScreen', 0x9F, 0x1F),
    ('CrystalNightmare', 0xD4, 0x20),
    ('OrientalLegend', 0xD5, 0x21),
    ('Surprise', 0xD6, 0x22),
)


def main():
    # No suitable S1/S2 cymbal sample. Never substitute the S2 scratch sample.
    SAMPLES['pRideBell'] = None
    reports = []
    for prefix, command, internal in SONGS:
        report = song(SOUND / f'music/Boss {prefix} Source.asm',
                      prefix, command, 6, zone='Boss')
        report.update(internal_id=internal, title=prefix,
                      arrangement='Original FM1..5/PSG1..3, S1/S2 DAC percussion; FM6 omitted.')
        reports.append(report)
    header = (SOUND / 'rom.asm').read_text().split('\t!org $80000', 1)[0]
    body = header + '\tinclude "sound/s3k/boss-placement.asm"\n\t!org BossMusicROM\n'
    body += 'BossMusicStart:\n\tshared BossMusicStart\n'
    for prefix, command, internal in SONGS:
        body += (f'Music{command:02X}:\n'
                 f'\tinclude "sound/s3k/music/Mus{command:02X} - Boss.asm"\n'
                 f'\tshared Music{command:02X}\n'
                 f'Music{command:02X}End:\n\tshared Music{command:02X}End\n')
    body += 'MusicD7:\n include "sound/s3k/music/MusD7 - Super Sonic.asm"\n shared MusicD7\nMusicD7End:\n shared MusicD7End\n'
    body += ('BossMusicEnd:\n\tshared BossMusicEnd\n'
             '\tif (BossMusicStart&$7FFF)<>0\n'
             '\tfatal "Boss music bank must start on a Z80 32KB boundary"\n\tendif\n'
             '\tif BossMusicEnd>BossMusicStart+$8000\n'
             '\tfatal "Boss music exceeds one Z80 bank"\n\tendif\n')
    (SOUND / 'boss-rom.asm').write_text(body)
    (SOUND / 'generated/boss-music-report.json').write_text(json.dumps(reports, indent=2)+'\n')
    print('Boss scores:', [(r['title'], r['slot'], r['dac_loop_ticks']) for r in reports])


if __name__ == '__main__':
    main()
