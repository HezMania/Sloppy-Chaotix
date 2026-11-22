"""Reconstruct every packed SSZ/AA terrain bank independently of the loader."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    results = {}
    for zone in ('SSZ', 'AA'):
        archive = (ROOT / f'_inc/{zone} Archive.asm').read_text()
        data = (ROOT / f'artunc/{zone} Shared Rows.bin').read_bytes()
        count = 0
        for level in range(1, 6):
            for variant in ('MD', 'SN'):
                section = archive.split(f'{zone}{level}_{variant}_Rows:', 1)[1]
                lines = []
                for line in section.splitlines():
                    if line and not line[0].isspace():
                        break
                    lines.append(line)
                offsets = map(int, re.findall(zone + r'_SharedRows\+(\d+)', '\n'.join(lines)))
                reconstructed = b''.join(data[o:o+512] for o in offsets)
                stem = f'{zone}{level}-{variant}'
                expected = (ROOT / f'artunc/{stem} Rows.bin').read_bytes()
                assert reconstructed == expected, stem
                count += len(expected) // 512
                compact = (ROOT / f'artunc/{stem} Runtime Chunks.bin').read_bytes()
                assert compact.ljust(32768, b'\0') == (ROOT / f'map128/{stem}.bin').read_bytes(), stem
        results[zone] = dict(chunk_row_records=count, unique_row_bytes=len(data),
                             reconstruction_exact=True, runtime_chunk_zero_fill_exact=True)
    (ROOT / '32x/generated/test-shared-row-packing.json').write_text(json.dumps(results, indent=2) + '\n')
    print(json.dumps(results))


if __name__ == '__main__':
    main()
