"""Full-console smoke test. Usage: python tools/test_sound.py PATH_TO_LIBRETRO_DLL.

Only the in-memory test ROM is instrumented. The shipping ROM is never patched.
The test hook requests sounds through PlaySound and snapshots Z80 state while
holding the bus, using the old (now unused) 68k sound-driver RAM as scratch.
"""
import ctypes as C
import json
import os
from pathlib import Path
import re
import struct
import subprocess
import sys
import wave
import zlib

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "sound/s3k/generated"


def address(label):
    text = Path(os.environ.get("ENGINE_TEST_LISTING",ROOT / "sonic.lst")).read_text(errors="replace")
    match = re.search(r"^([0-9A-F]{8})[^\n]*\b" + label + r":", text, re.M)
    assert match, label
    return int(match[1], 16)


def hook_base():
    rom = Path(os.environ.get("ENGINE_TEST_ROM",ROOT / "s1built.bin")).read_bytes()
    if 0x880000<=address("PlaySound")<0x900000:
        from test_32x_sonic import diagnostic_rom_address,rom_bytes
        base=diagnostic_rom_address(offset=0xC00,size=256)
        assert rom_bytes(rom,base,256)==b"\xff"*256,"Sound diagnostic reservation is occupied"
        return base
    if len(rom) >= 0x400000:
        # Keep instrumentation in native ROM space, below the fixed sound banks.
        assert rom[0x7FF00:0x80000] == bytes([255])*256, "Test hook padding is occupied"
        return 0x7FF00
    return len(rom)


def test_rom():
    hook = OUT / "test-hook.asm"
    hook.write_text(f"""\torg ${hook_base():X}
\tmoveq #0,d0
\tmove.b ($FFFFF5C0).w,d0
\tbeq.s snapshot
\tclr.b ($FFFFF5C0).w
\tjsr (${address('PlaySound'):X}).l
snapshot:
\ttst.b ($FFFFF5C1).w
\tbeq.s done
\tclr.b ($FFFFF5C1).w
\tmove.w #$100,($A11100).l
waitbus:
\tbtst #0,($A11100).l
\tbne.s waitbus
\tmove.b ($FFFFF5C2).w,d1
\tbeq.s nosample
\tclr.b ($FFFFF5C2).w
\tmove.b d1,($A01C30).l
nosample:
\tlea ($A01BF0).l,a0
\tlea ($FFFFA000).w,a1
\tmove.w #$40F,d0
copy:
\tmove.b (a0)+,(a1)+
\tdbf d0,copy
\tmove.w #0,($A11100).l
done:
\trts
""")
    result = subprocess.run([str(ROOT / "asm68k.exe"), "/p", "/o", "ae-",
                             "sound/s3k/generated/test-hook.asm,sound/s3k/generated/test-hook.bin"],
                            cwd=ROOT, capture_output=True)
    assert result.returncode == 0, result.stdout
    rom = bytearray(Path(os.environ.get("ENGINE_TEST_ROM",ROOT / "s1built.bin")).read_bytes())
    from test_32x_sonic import physical_rom_offset,patch_rom,pack_rom,rom_bytes
    assert rom_bytes(rom,address("VBla_Music"),2)==bytes.fromhex("4eb9"),"Unexpected music callback prefix"
    pack_rom(">I",rom,address("VBla_Music")+2,hook_base())
    payload = (OUT / "test-hook.bin").read_bytes()
    if physical_rom_offset(hook_base()) < len(rom):
        assert len(payload) <= 256
        patch_rom(rom,hook_base(),payload)
    else:
        rom.extend(payload)
    rom[0x1A4:0x1A8] = struct.pack(">I", len(rom) - 1)
    rom[0x18E:0x190] = struct.pack(">H", sum(int.from_bytes(rom[i:i+2], "big") for i in range(0x200, len(rom), 2)) & 65535)
    return bytes(rom)


class Variable(C.Structure):
    _fields_ = [("key", C.c_char_p), ("value", C.c_char_p)]


class Game(C.Structure):
    _fields_ = [("path", C.c_char_p), ("data", C.c_void_p),
                ("size", C.c_size_t), ("meta", C.c_char_p)]


class Core:
    def __init__(self, path, region="auto"):
        self.region = region.encode()
        self.dll = C.CDLL(str(Path(path).resolve()))
        self.options = {}
        self.strings = [str(OUT).encode()]
        self.buttons = set()
        self.buttons2 = set()
        self.audio = bytearray()
        self.frame = None
        self.format = 0
        self.xor = 1

        def env(cmd, ptr):
            cmd &= 0xFFFF
            if cmd in (9, 30, 31):
                C.cast(ptr, C.POINTER(C.c_char_p))[0] = self.strings[0]
                return True
            if cmd == 3:
                C.cast(ptr, C.POINTER(C.c_bool))[0] = True
                return True
            if cmd == 10:
                self.format = C.cast(ptr, C.POINTER(C.c_uint))[0]
                return True
            if cmd == 15:
                v = C.cast(ptr, C.POINTER(Variable))
                if v[0].key not in self.options:
                    return False
                v[0].value = self.options[v[0].key]
                return True
            if cmd == 16:
                v = C.cast(ptr, C.POINTER(Variable))
                i = 0
                while v[i].key:
                    value = v[i].value.split(b"; ", 1)[-1].split(b"|")[0]
                    if v[i].key == b"genesis_plus_gx_region_detect":
                        value = self.region
                    if v[i].key == b"picodrive_region" and self.region == b"pal":
                        value = b"Europe"
                    if v[i].key == b"picodrive_drc" and os.environ.get("ENGINE_TEST_DISABLE_DRC") == "1":
                        value = b"disabled"
                    self.strings.append(value)
                    self.options[v[i].key] = value
                    i += 1
                return True
            if cmd == 17:
                C.cast(ptr, C.POINTER(C.c_bool))[0] = False
                return True
            if cmd in (39, 52):
                C.cast(ptr, C.POINTER(C.c_uint))[0] = 0
                return True
            return cmd in (1, 11, 18, 35, 37)

        def video(ptr, w, h, pitch):
            if ptr and ptr != C.c_void_p(-1).value:
                self.frame = (C.string_at(ptr, h * pitch), w, h, pitch, self.format)

        def batch(ptr, n):
            self.audio.extend(C.string_at(ptr, n * 4))
            return n

        types = [C.CFUNCTYPE(C.c_bool, C.c_uint, C.c_void_p),
                 C.CFUNCTYPE(None, C.c_void_p, C.c_uint, C.c_uint, C.c_size_t),
                 C.CFUNCTYPE(None, C.c_int16, C.c_int16),
                 C.CFUNCTYPE(C.c_size_t, C.c_void_p, C.c_size_t),
                 C.CFUNCTYPE(None),
                 C.CFUNCTYPE(C.c_int16, C.c_uint, C.c_uint, C.c_uint, C.c_uint)]
        funcs = [env, video, lambda l, r: None, batch, lambda: None,
                 lambda p, d, i, b: int(b in (self.buttons if p == 0 else self.buttons2) if p < 2 else 0)]
        self.callbacks = [t(f) for t, f in zip(types, funcs)]
        for name, callback in zip(["environment", "video_refresh", "audio_sample",
                                   "audio_sample_batch", "input_poll", "input_state"], self.callbacks):
            fn = getattr(self.dll, "retro_set_" + name)
            fn.argtypes = [type(callback)]
            fn(callback)
        self.dll.retro_init()
        rom = test_rom()
        # PicoDrive opens the full path even when Game.data is supplied. A
        # shared filename lets parallel instrumented checks load another
        # process's ROM, or catch its partially written file.
        rom_path = OUT / f"test-rom-{os.getpid()}.bin"
        rom_path.write_bytes(rom)
        self.storage = C.create_string_buffer(rom)
        game = Game(str(rom_path).encode(), C.cast(self.storage, C.c_void_p), len(rom), None)
        self.dll.retro_load_game.argtypes = [C.POINTER(Game)]
        self.dll.retro_load_game.restype = C.c_bool
        try:
            assert self.dll.retro_load_game(C.byref(game))
        finally:
            # The core has copied the cartridge into memory before returning.
            try:
                rom_path.unlink()
            except PermissionError:
                pass
        self.dll.retro_get_memory_data.argtypes = [C.c_uint]
        self.dll.retro_get_memory_data.restype = C.c_void_p
        self.ram = (C.c_ubyte * 65536).from_address(self.dll.retro_get_memory_data(2))

    def run(self, n):
        for _ in range(n):
            self.dll.retro_run()

    def byte(self, a, value=None):
        i = (a & 65535) ^ self.xor
        if value is None:
            return self.ram[i]
        self.ram[i] = value & 255

    def word(self, a, value=None):
        if value is None:
            return self.byte(a) * 256 + self.byte(a + 1)
        self.byte(a, value >> 8)
        self.byte(a + 1, value)

    def snapshot(self):
        self.byte(0xF5C1, 1)
        self.run(2)
        assert self.byte(0xF5C1) == 0, "test VBlank hook did not execute"
        return bytes(self.byte(0xA000 + i) for i in range(0x410))

    def command(self, cmd, frames=120):
        self.byte(0xF5C0, cmd)
        self.run(frames)
        assert self.byte(0xF5C0) == 0, "sound request was not consumed"

    def save_frame(self, filename):
        raw, w, h, pitch, fmt = self.frame
        pixels = bytearray()
        for y in range(h):
            pixels.append(0)
            for x in range(w):
                if fmt == 1:
                    b, g, r, _ = raw[y * pitch + x * 4:y * pitch + x * 4 + 4]
                else:
                    v = struct.unpack_from("<H", raw, y * pitch + x * 2)[0]
                    r, g, b = (((v >> 11) & 31) * 255 // 31, ((v >> 5) & 63) * 255 // 63, (v & 31) * 255 // 31)
                pixels.extend((r, g, b))
        def chunk(tag, data):
            return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data))
        (OUT / filename).write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(pixels)) + chunk(b"IEND", b""))


def main():
    c = Core(sys.argv[1])
    c.run(720)
    print("Boot mode:", c.byte(0xF600), "reverse lane:", c.ram[0xF600], flush=True)
    c.save_frame("test-title.png")
    c.word(0xff84, 0)  # Isolate legacy audio fixtures from partner graphics buffers.
    c.buttons.add(3)  # Start
    c.run(2)
    c.buttons.clear()
    c.word(0xFE10, 0x0100)
    c.run(240)
    print("Level mode", c.byte(0xF600), "zone/act", c.word(0xFE10), "debug", c.byte(0xFFFA), flush=True)
    assert c.byte(0xF600) == 0x0C and c.word(0xFE10) == 0x0100
    assert c.byte(0xFFFA) == 1, "debug not available by default"
    c.save_frame("test-ghz.png")
    state = c.snapshot()
    (OUT / "test-z80-state.bin").write_bytes(state)
    # B toggles placement mode without the title cheat or holding A at entry.
    c.buttons.add(0)
    c.run(1)
    c.buttons.clear()
    c.run(2)
    assert c.word(0xFE08) != 0, "B did not enter placement mode"
    c.save_frame("test-debug.png")
    c.buttons.add(0)
    c.run(1)
    c.buttons.clear()
    c.run(2)
    assert c.word(0xFE08) == 0, "B did not leave placement mode"
    symbols = {k: int(v, 16) for k, v in re.findall(
        r"#define (\w+) 0x([0-9A-Fa-f]+)",
        (ROOT / "sound/s3k/driver.h").read_text(errors="replace"))}
    def field(state, name):
        return state[symbols[name] - 0x1BF0]
    def track_flags(state, start, end):
        return [state[a - 0x1BF0] for a in range(symbols[start], symbols[end], symbols["TrackSize"])]
    music = []
    c.audio.clear()
    for cmd in [0x81, 0x87, 0x8A, 0x8C, 0x8E, 0x8F, 0x90, 0x92]:
        c.command(cmd, 30)
        snap = c.snapshot()
        assert any(v & 128 for v in track_flags(snap, "zTracksStart", "zTracksEnd")), hex(cmd)
        music.append(hex(cmd))
    c.command(0x81, 30)
    for cmd in [0xA0, 0xB5, 0xAC, 0xCF]:
        c.command(cmd, 2)
        snap = c.snapshot()
        assert any(v & 128 for v in track_flags(snap, "zTracksSFXStart", "zTracksSFXEnd")), hex(cmd)
        c.run(120)
    c.command(0xE4, 5)
    ring_pan = []
    for _ in range(2):
        c.command(0xB5, 8)
        snap = c.snapshot()
        tracks = range(symbols["zTracksSFXStart"] - 0x1BF0,
                       symbols["zTracksSFXStart"] - 0x1BF0 + 4 * symbols["TrackSize"], symbols["TrackSize"])
        playing = [a for a in tracks if snap[a] & 128]
        assert len(playing) == 1, "ring did not use one FM track"
        ring_pan.append(snap[playing[0] + 10] & 0xC0)
        c.run(120)
    assert set(ring_pan) == {0x40, 0x80}, ("ring stereo alternation failed", ring_pan)
    # Rings must not replace rolling/checkpoints, or an existing non-ring FM3 owner.
    rom_symbols = {k: int(v, 16) for k, v in re.findall(
        r"#define (\w+) 0x([0-9A-Fa-f]+)",
        (ROOT / "sound/s3k/rom.h").read_text(errors="replace"))}
    bank = (OUT / "rom.bin").read_bytes()
    for sound, channel in [(0xBE, 1), (0xA1, 2), (0xB9, 0)]:
        c.command(0xE4, 5)
        c.command(sound, 6)
        snap = c.snapshot()
        track = symbols["zTracksSFXStart"] - 0x1BF0 + channel * symbols["TrackSize"]
        voice = bank[rom_symbols[f"Sound{sound:02X}"] - 0x80000:][:2]
        assert snap[track] & 128 and snap[track+0x2A:track+0x2C] == voice
        for _ in range(2):
            c.command(0xB5, 3)
            snap = c.snapshot()
            assert snap[track] & 128 and snap[track+0x2A:track+0x2C] == voice, (
                "ring interrupted gameplay effect", hex(sound))
        c.run(160)
        assert not c.snapshot()[track] & 128, "protected effect failed to finish"
    # Repeated rings must never claim the melody channels. Check retriggering,
    # ownership and stereo alternation under a stream of closely spaced rings.
    c.command(0xE4, 5)
    c.command(0x81, 60)
    snap = c.snapshot()
    lead = symbols["zSongFM1"] - 0x1BF0 + 2 * symbols["TrackSize"]
    lead_before = snap[lead:lead+symbols["TrackSize"]]
    speaker = field(snap, "zRingSpeaker")
    for _ in range(16):
        c.command(0xB5, 3)
        snap = c.snapshot()
        assert field(snap, "zRingSpeaker") == speaker ^ 1, "ring retrigger was incorrectly rejected"
        speaker ^= 1
        for i in range(3):
            track = symbols["zSongFM1"] - 0x1BF0 + i * symbols["TrackSize"]
            assert not snap[track] & 4, "ring stole an FM1/FM2/FM3 melody channel"
        owner = "zRingOwnerFM4" if speaker else "zRingOwnerFM5"
        assert field(snap, owner) == 1, "ring channel ownership not recorded"
    assert snap[lead:lead+symbols["TrackSize"]] != lead_before, "melody stopped progressing"
    c.run(90)
    snap = c.snapshot()
    for i in range(5):
        track = symbols["zSongFM1"] - 0x1BF0 + i * symbols["TrackSize"]
        assert not snap[track] & 4, "music channel did not return after ring ended"
    # With both effect channels occupied, keep both sounds instead of stealing
    # a melody channel. Ring playback must recover when the effects finish.
    c.command(0xBE, 6)
    c.command(0xA1, 6)
    snap = c.snapshot()
    voices = []
    for i in [1, 2]:
        track = symbols["zTracksSFXStart"] - 0x1BF0 + i * symbols["TrackSize"]
        voices.append(snap[track+0x2A:track+0x2C])
    speaker = field(snap, "zRingSpeaker")
    c.command(0xB5, 3)
    snap = c.snapshot()
    assert field(snap, "zRingSpeaker") == speaker, "ring should yield when both channels are busy"
    for i, voice in zip([1, 2], voices):
        track = symbols["zTracksSFXStart"] - 0x1BF0 + i * symbols["TrackSize"]
        assert snap[track] & 128 and snap[track+0x2A:track+0x2C] == voice
    c.run(160)
    c.command(0xB5, 6)
    assert field(c.snapshot(), "zRingSpeaker") == speaker ^ 1, "ring did not recover after busy channels cleared"
    # 1-up must restore the interrupted song, rather than leaving silence.
    c.command(0x81, 30)
    original_tempo = field(c.snapshot(), "zCurrentTempo")
    c.command(0x88, 600)
    assert field(c.snapshot(), "zCurrentTempo") == original_tempo, "1-up did not restore GHZ"
    c.command(0xE2, 5)
    assert field(c.snapshot(), "zTempoSpeedup") == 3
    c.command(0xE3, 5)
    assert field(c.snapshot(), "zTempoSpeedup") == 0
    # Exercise actual game pause, including frozen Z80 music tracks.
    c.buttons.add(3)
    c.run(1)
    c.buttons.clear()
    c.run(2)
    paused = c.snapshot()
    assert field(paused, "zPauseFlag") == 2, "sound driver did not pause"
    c.run(30)
    still = c.snapshot()
    lo, hi = symbols["zTracksStart"] - 0x1BF0, symbols["zTracksEnd"] - 0x1BF0
    assert paused[lo:hi] == still[lo:hi], "music progressed while paused"
    c.buttons.add(3)
    c.run(1)
    c.buttons.clear()
    c.run(3)
    assert field(c.snapshot(), "zPauseFlag") == 0, "sound driver did not resume"
    # Trigger the DAC loop through a test-only mailbox, then verify each
    # original S1 drum and every pitched S2 alias starts and finishes.
    c.command(0xE4, 5)
    drums = [1, 2, 3, 8, 9, 10, 11] + list(range(0x20, 0x31))
    for sample in drums:
        c.byte(0xF5C2, sample)
        snap = c.snapshot()
        assert field(snap, "zDACIndex") & 0x7F == sample, ("DAC did not start", sample)
        begin = len(c.audio)
        c.run(100)
        snap = c.snapshot()
        assert field(snap, "zDACIndex") == 0, ("DAC did not finish", sample)
        pcm = struct.unpack("<" + "h" * ((len(c.audio)-begin)//2), c.audio[begin:])
        assert max(pcm)-min(pcm) > 100, ("silent drum", sample)
    c.command(0xE4, 5)
    revs=[]
    for _ in range(3):
        c.command(0xD1, 3)
        snap=c.snapshot()
        revs.append(field(snap, "zSpindashRev"))
        assert any(v & 128 for v in track_flags(snap, "zTracksSFXStart", "zTracksSFXEnd")), "Spindash rev did not play"
    assert revs[0] > 0 and revs[0] < revs[1] < revs[2], ("Spindash pitch did not rise", revs)
    c.command(0xD2, 2)
    snap=c.snapshot()
    start=symbols["zTracksSFXStart"]-0x1BF0
    assert snap[start+2*symbols["TrackSize"]]&128, "Release FM channel missing"
    assert snap[start+6*symbols["TrackSize"]]&128, "Release PSG channel missing"
    c.run(200)
    c.command(0x81, 180)
    audio_samples = struct.unpack("<" + "h" * (len(c.audio) // 2), c.audio)
    assert max(audio_samples) > 100 and min(audio_samples) < -100, "silent audio output"
    with wave.open(str(OUT / "test-playback.wav"), "wb") as f:
        f.setnchannels(2)
        f.setsampwidth(2)
        f.setframerate(48000)
        f.writeframes(c.audio)
    report = {"boot": True, "ghz": True, "debug_default_and_B_toggle": True,
              "music_commands": music, "effects_and_stereo_rings": True, "rings_preserve_roll_checkpoint_and_collapse": True,
              "rapid_rings_preserve_melody_and_restore_accompaniment": True,
              "rings_yield_when_both_effect_channels_are_busy": True, "one_up_restores_music": True,
              "pause_freezes_tracks_and_resume": True, "speed_shoes": True,
              "spindash_rev_and_release": True, "drum_aliases_played": len(drums), "audio_bytes": len(c.audio), "core": "Genesis Plus GX"}
    (OUT / "test-report.json").write_text(json.dumps(report, indent=2))
    c.dll.retro_unload_game()
    c.dll.retro_deinit()
    print(json.dumps(report), flush=True)
    pal = Core(sys.argv[1], region="pal")
    pal.run(720)
    pal.buttons.add(3)
    pal.run(2)
    pal.buttons.clear()
    pal.run(240)
    assert pal.byte(0xF600) == 0x0C
    assert field(pal.snapshot(), "zPalFlag") == 1, "PAL sound compensation not enabled"
    pal.dll.retro_unload_game()
    pal.dll.retro_deinit()
    report["pal_boot_and_tempo_compensation"] = True
    (OUT / "test-report.json").write_text(json.dumps(report, indent=2))
    print("PAL boot/tempo compensation passed.", flush=True)


if __name__ == "__main__":
    main()
