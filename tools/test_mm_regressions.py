"""Shared regressions for the Marina Madness port; never changes timing limits.

ENGINE_TEST_ROM/LISTING/SH2_LISTING may select an immutable staged cartridge.
AA-specific source, interaction, audio and busy checks keep their own reports.
"""
import concurrent.futures
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / '32x/generated'


def main():
    jobs = [(test, region) for test in (
        'test_32x_sonic', 'test_32x_objects', 'test_32x_hud',
        'test_32x_explosions', 'test_spindash_curves', 'test_bbz_times',
        'test_powerup_timers', 'test_ssz_stage_loading', 'test_ssz_scenery',
    ) for region in ('auto', 'pal')]
    jobs += [('test_32x_bbz_art', f'perf{n if n > 1 else ""}-auto')
             for n in range(1, 6)]
    jobs += [('test_32x_bbz_art', 'perf5-pal')]
    jobs += [('test_ring_loss', region) for region in ('auto', 'pal')]
    rom = Path(os.environ.get('ENGINE_TEST_ROM', ROOT / 'sonic-engine.32x'))
    digest = hashlib.sha256(rom.read_bytes()).hexdigest()

    def run(job):
        name, arg = job
        path = OUT / f'mm-shared-{name}-{arg}.log'
        command = [sys.executable]
        if os.environ.get('ENGINE_TEST_ROM'):
            command += [str(ROOT / 'tools/test_staged.py'), name + '.py', arg]
        else:
            command += [str(ROOT / 'tools' / (name + '.py')), arg]
        with path.open('w') as log:
            result = subprocess.run(command, cwd=ROOT, stdout=log,
                                    stderr=subprocess.STDOUT)
        print(f'{"PASS" if result.returncode == 0 else "FAIL"} {name} {arg}', flush=True)
        return dict(test=name, case=arg, passed=result.returncode == 0,
                    log=str(path.relative_to(ROOT)))

    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(run, jobs))
    results += [run(('test_32x', case)) for case in
                ('md', 'ntsc', 'pal', 'ntsc-shield', 'pal-shield')]
    assert digest == hashlib.sha256(rom.read_bytes()).hexdigest(), 'ROM changed during checks'
    (OUT / 'test-mm-shared-regressions.json').write_text(
        json.dumps(dict(rom_sha256=digest, results=results), indent=2) + '\n')
    assert all(row['passed'] for row in results), 'See failed test logs'


if __name__ == '__main__':
    main()
