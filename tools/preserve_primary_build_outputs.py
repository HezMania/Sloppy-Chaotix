"""Run a diagnostic command while preserving primary ROM/listing, even on failure."""
import argparse, hashlib, subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
PRIMARY=('sonic-engine.32x','sonic32x.lst')
def run_preserving(command):
    saved={name:(ROOT/name).read_bytes() if (ROOT/name).exists() else None for name in PRIMARY}
    try:
        return subprocess.call(command,cwd=ROOT)
    finally:
        for name,data in saved.items():
            p=ROOT/name
            if data is None:
                if p.exists(): p.unlink()
            else:
                # Avoid reopening an unchanged primary that an emulator may map.
                # Mutating commands still restore the exact pre-build bytes.
                if not p.exists() or p.read_bytes()!=data:
                    p.write_bytes(data)
                if hashlib.sha256(p.read_bytes()).digest()!=hashlib.sha256(data).digest():
                    raise RuntimeError('Failed to restore primary output: '+name)
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command',nargs=argparse.REMAINDER)
    args=parser.parse_args()
    cmd=args.command
    if cmd and cmd[0]=='--': cmd=cmd[1:]
    if not cmd: parser.error('a diagnostic command is required')
    raise SystemExit(run_preserving(cmd))
if __name__=='__main__': main()
