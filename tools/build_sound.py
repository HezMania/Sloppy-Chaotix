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
    from build_super_music import main as build_super_music
    build_super_music()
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
    # Preserve the original FF holes inside the relocated fixed sound container.
    # All streams retain their original low15 bits and byte order; only physical banks move.
    if any(v != 0xFF for v in rom[0x75000:0x75800]):
        raise RuntimeError('Sound data changed historical FF padding at $75000..$757FF')
    if addresses['SilentSampleEnd'] > 0x75800 or any(v != 0xFF for v in rom[0x75800:0x76000]):
        raise RuntimeError('DAC data changed historical FF padding at $75800..$75FFF')
    if addresses['MusicSodaPopEnd'] > 0x76B30 or any(v != 0xFF for v in rom[0x76B30:0x76C00]):
        raise RuntimeError('Sound data changed historical FF padding at $76B30..$76BFF')
    if addresses['MusicSodaPopEnd'] > 0x76C00 or any(v != 0xFF for v in rom[0x76C00:0x77000]):
        raise RuntimeError('Sound data changed historical FF padding at $76C00..$76FFF')
    if addresses['SEGA_PCM_End'] > 0x7E978 or any(v != 0xFF for v in rom[0x7E978:0x80000]):
        raise RuntimeError('Sound data changed historical FF padding at $7E978')
    # Preserve the raw source container's FF gap between SFX and World tracks.
    # The final RV0 layout may overlay ONLY the terrain_wrappers code group at
    # physical68C00..6F200; it must prove all bytes outside that owned gap exact.
    # Never put this overlay into rom.bin: rebuilds retain original audio bytes.
    if any(value != 0xFF for value in rom[0x68C00:0x6F200]):
        raise RuntimeError("SFX data changed historical FF padding")
    assert addresses["Music97"] == 0x6F200 and addresses["MusicWorld97End"] <= addresses["Music98"] < addresses["MusicWorld98End"] <= 0x70000
    assert addresses["MusicCombiEnd"] == addresses["Music9C"] < addresses["MusicSodaPopEnd"] <= 0x78000
    assert addresses["MusicWorld99End"] <= 0x68000
    if not 0x78000 < len(rom) <= 0x80000:
        raise RuntimeError(f"Unexpected sound ROM size: {len(rom):X}")
    (OUT / "rom.bin").write_bytes(rom[0x60000:].ljust(0x20000, b"\xff"))
    host = assemble("driver")
    driver = (OUT / "driver-full.bin").read_bytes()
    if len(driver) != 0x2000:
        raise RuntimeError(f"Z80 image must be 8192 bytes, got {len(driver)}")
    (OUT / "driver.bin").write_bytes(driver)
    (OUT / "host-constants.asm").write_text("".join(
        f"S3K_{key}: equ ${value:X}\n" for key, value in host.items()))
    manifest = dict(runtime_RV=0, fixed_mirror=0x880000,
                    main_physical_base=0x60000, main_CPU_base=0x8E0000,
                    main_bytes=0x20000, boss_physical_base=boss_start,
                    boss_CPU_base=0x880000+boss_start, boss_bytes=boss_end-boss_start,
                    Z80_ninth_bank_bit=1, Z80_low_bank_formula="0x10+(physical>>15)",
                    bank900000_not_used_by_sound=True,
                    final_layout_native_overlay_whitelist=[dict(owner="terrain_wrappers",physical_start=0x68C00,physical_end=0x6F200,raw_source_must_be_FF=True)])
    assert boss_start == 0x58000 and boss_end <= 0x60000
    assert all(0x58000 <= value < 0x80000 for key,value in addresses.items()
               if key.startswith(("Music", "Sound")) and not key.endswith("End"))
    (OUT / "rv0-address-map.json").write_text(__import__("json").dumps(manifest,indent=2)+"\n")
    (OUT / "fixed-window.asm").write_text("S3K_MainSoundPhysicalBase: equ $60000\nS3K_MainSoundCPUBase: equ $8E0000\nS3K_BossSoundPhysicalBase: equ $58000\nS3K_BossSoundCPUBase: equ $8D8000\n")
    print("S3K sound: RV0 fixed mirror, main four banks and original boss bank built.")


if __name__ == "__main__":
    main()
