"""Run the shared rendering/gameplay checks after an SSZ build.

SSZ-specific source, object and busy-scene tests are separate so failures retain
their detailed reports. This runner never rebuilds or changes timing limits.
"""
import concurrent.futures
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / '32x/generated'


def main():
    jobs = [(test, region) for test in (
        'test_32x_sonic', 'test_32x_objects', 'test_32x_hud', 'test_32x_explosions',
        'test_spindash_curves', 'test_bbz_times', 'test_powerup_timers',
        'test_ssz_stage_loading',
    ) for region in ('auto', 'pal')]
    jobs += [('test_32x_bbz_art', f'perf{n if n > 1 else ""}-auto')
             for n in range(1, 6)]
    jobs += [('test_32x_bbz_art', 'perf5-pal')]
    digest = hashlib.sha256((ROOT / 'sonic-engine.32x').read_bytes()).hexdigest()

    def run(job):
        name, arg = job
        path = OUT / f'ssz-final-{name}-{arg}.log'
        with path.open('w') as log:
            result = subprocess.run([sys.executable, str(ROOT / 'tools' / (name + '.py')), arg],
                                    cwd=ROOT, stdout=log, stderr=subprocess.STDOUT)
        print(f'{"PASS" if result.returncode == 0 else "FAIL"} {name} {arg}', flush=True)
        return dict(test=name, region=arg, passed=result.returncode == 0, log=str(path))

    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(run, jobs))
    assert digest == hashlib.sha256((ROOT / 'sonic-engine.32x').read_bytes()).hexdigest(), 'ROM changed during checks'
    (OUT / 'test-ssz-shared-regressions.json').write_text(
        json.dumps(dict(rom_sha256=digest, results=results), indent=2) + '\n')
    assert all(row['passed'] for row in results), 'See failed test logs'


if __name__ == '__main__':
    main()
