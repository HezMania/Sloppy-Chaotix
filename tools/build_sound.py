"""Build the S3K Z80 driver and its cartridge banks with the bundled AS tools."""
from pathlib import Path
import os
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
SOUND = ROOT / "sound/s3k"
OUT = SOUND / "generated"


def run(args, log):
    env = dict(os.environ, AS_MSGPATH=str(ROOT / "tools/as"))
    result = subprocess.run([str(x) for x in args], cwd=ROOT, env=env,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    log.write_bytes(result.stdout)
    if result.returncode:
        raise RuntimeError(result.stdout.decode(errors="replace"))


def assemble(name):
    run([ROOT / "tools/as/asw.exe", "-q", "-xx", "-c", "-L", "-A", "-U",
         "-i", str(ROOT), SOUND / f"{name}.asm"], OUT / f"{name}-build.log")
    run([ROOT / "tools/p2bin.exe", SOUND / f"{name}.p", OUT / f"{name}-full.bin"],
        OUT / f"{name}-convert.log")
    return dict((key, int(value, 16)) for key, value in re.findall(
        r"#define (\w+) 0x([0-9A-Fa-f]+)",
        (SOUND / f"{name}.h").read_text(errors="replace")))


def main():
    OUT.mkdir(exist_ok=True)
    from build_bbz_music import main as build_bbz_music
    build_bbz_music()
    from build_ssz_music import main as build_ssz_music
    build_ssz_music()
    from build_aa_music import main as build_aa_music
    build_aa_music()
    from build_mm_music import main as build_mm_music
    build_mm_music()
    from build_cttz_music import main as build_cttz_music
    build_cttz_music()
    from build_island_music import main as build_island_music
    build_island_music()
    from build_world_music import main as build_world_music
    build_world_music()
    from build_egg_music import main as build_egg_music
    build_egg_music()
    from build_boss_music import main as build_boss_music
    build_boss_music()
    boss_addresses = assemble("boss-rom")
    boss_full = (OUT / "boss-rom-full.bin").read_bytes()
    boss_start, boss_end = boss_addresses["BossMusicStart"], boss_addresses["BossMusicEnd"]
    if boss_start & 0x7FFF or boss_end-boss_start > 0x8000:
        raise RuntimeError("Boss music bank placement/size is invalid")
    # Only streams are resident ROM data; the remainder is separately audited
    # native arena storage and must never be padded over on the next rebuild.
    (OUT / "bossmusic.bin").write_bytes(boss_full[boss_start:boss_end])
    # S1 $80 means hold the last envelope value; S3K $80 means restart.
    # A S3K $82 jump back to the last value preserves S1 hold semantics.
    for i in range(1, 10):
        envelope = (ROOT / f"sound/psg/psg{i}.bin").read_bytes()
        if envelope[-1] != 0x80:
            raise RuntimeError("Unexpected S1 PSG envelope terminator")
        (OUT / f"psg{i}.bin").write_bytes(envelope[:-1] + bytes([0x82, len(envelope)-2]))
    addresses = assemble("rom")
    addresses.update(boss_addresses)
    (OUT / "rom-addresses.asm").write_text("".join(
        f"{key} = ${value:X}\n" for key, value in addresses.items()))
    # p2bin retains the cartridge's leading address space. Only store the banks.
    rom = (OUT / "rom-full.bin").read_bytes()
    # Diagnostic native update credits own only the former FF padding here.
    # Music/DAC/PCM streams and their original addresses remain untouched.
    if addresses['MusicSodaPopEnd'] > 0x96C00 or any(v != 0xFF for v in rom[0x96C00:0x97000]):
        raise RuntimeError('Sound data overlaps boss update credits at $96C00..$96FFF')
    if addresses['SEGA_PCM_End'] > 0x9E978 or any(v != 0xFF for v in rom[0x9E978:0xA0000]):
        raise RuntimeError('Sound data overlaps the Knuckles code padding at $9E978')
    # $88C00..$8FFFF belongs to transition-only native CTTZ art. It is
    # outside all SFX streams; reject future sound growth into that space.
    if any(value != 0xFF for value in rom[0x88C00:0x8F200]):
        raise RuntimeError("SFX data overlaps reserved CTTZ transition art padding")
    assert addresses["Music97"] == 0x8F200 and addresses["MusicWorld97End"] <= addresses["Music98"] < addresses["MusicWorld98End"] <= 0x90000
    assert addresses["MusicCombiEnd"] == addresses["Music9C"] < addresses["MusicSodaPopEnd"] <= 0x98000
    assert addresses["MusicWorld99End"] <= 0x88000
    if not 0x98000 < len(rom) <= 0xA0000:
        raise RuntimeError(f"Unexpected sound ROM size: {len(rom):X}")
    (OUT / "rom.bin").write_bytes(rom[0x80000:].ljust(0x20000, b"\xff"))
    host = assemble("driver")
    driver = (OUT / "driver-full.bin").read_bytes()
    if len(driver) != 0x2000:
        raise RuntimeError(f"Z80 image must be 8192 bytes, got {len(driver)}")
    (OUT / "driver.bin").write_bytes(driver)
    (OUT / "host-constants.asm").write_text("".join(
        f"S3K_{key}: equ ${value:X}\n" for key, value in host.items()))
    print("S3K sound: driver and four cartridge banks built.")


if __name__ == "__main__":
    main()
