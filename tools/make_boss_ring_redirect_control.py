"""Isolated shared-tail ring control. Never edits shipping sources or private assets.

Requires a matching immutable ROM/listing/symbol directory. The appended code is
transition-loaded with the shared payload; no gameplay cartridge accesses occur.
Old shared-end based profiling must not be applied to this control.
"""
import argparse, hashlib, json, re, struct
from pathlib import Path
from probe_boss_pipeline_gpu_phases import assemble

ROOT = Path(__file__).resolve().parents[1]

def label(text, name):
    return int(re.search(r'^([0-9A-F]+)[^\n]*\b' + re.escape(name) + ':', text, re.M)[1], 16)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('rom', type=Path)
    p.add_argument('output', type=Path)
    args = p.parse_args()
    args.rom = args.rom.resolve()
    args.output = args.output.resolve()
    assert args.rom.resolve() != args.output.resolve()
    raw = args.rom.read_bytes()
    listing = args.rom.with_name(args.rom.stem + '-sh2.lst').read_text()
    symbols = args.rom.with_name(args.rom.stem + '-symbols')
    size = struct.unpack_from('>I', raw, 0x3dc)[0]
    assert struct.unpack_from('>II', raw, 0x3d4) == (0xa0000, 0)
    assert size % 4 == 0 and size < 0x3f200
    start = 0x06000000 + size
    hook = label(listing, 'ObjectCTTZSpecialRecord')
    assert hook % 4 == 0, 'Absolute trampoline requires an aligned entry'
    offsets = []
    for name in ('bbz', 'ssz', 'aa', 'cttz', 'final'):
        report = json.loads((symbols / ('boss-' + name + '-render-source.json')).read_text())
        private = (symbols / ('boss-' + name + '-kernel-0.lst')).read_text()
        offset = report['kernel_offsets'][0] + label(private, 'BossClipState')
        assert 0 <= offset < 65536
        offsets.append(offset)
    equates = '\n'.join(f'{n}: equ ${label(listing,n):X}' for n in
                        ('ObjectArtBank','CameraOffset','BGTexture','PackedFrame','ObjectSpriteRecord'))
    source = f''' org ${start:X}
{equates}
RingRedirect:
 mov.w @(4,r1),r0
 extu.b r0,r0
 cmp/eq #32,r0
 bf Legacy
 mov.l #$20000000+ObjectArtBank,r0
 mov.l @r0,r2
 add #-10,r2
 mov #4,r3
 cmp/hi r3,r2
 bt Legacy
 mov.l #$20000000+CameraOffset,r3
 mov.l @r3+,r0
 tst r0,r0
 bf Legacy
 mov.l @r3,r0
 tst r0,r0
 bf Legacy
 mov.l #ClipOffsets,r3
 shll r2
 add r2,r3
 mov.w @r3,r4
 extu.w r4,r4
 mov.l #$20000000+BGTexture,r3
 add r4,r3
 mov.l @r3+,r0
 tst r0,r0
 bf Legacy
 mov.l @r3+,r0
 mov.w #319,r4
 cmp/eq r4,r0
 bf Legacy
 mov.l @r3+,r0
 tst r0,r0
 bf Legacy
 mov.l @r3,r0
 mov.w #223,r4
 cmp/eq r4,r0
 bf Legacy
 mov.w @(4,r1),r0
 mov.w #$3800,r4
 and r4,r0
 mov.w #$0401,r4
 or r4,r0
 mov.w r0,@(4,r1)
 mov.l #ObjectSpriteRecord,r0
 jmp @r0
 nop
Legacy:
 mov.l #$20000000+PackedFrame,r3
 mov.w @r1,r2
 mov.w @(12,r3),r0
 mov.w #$3FFF,r4
 and r4,r0
 sub r0,r2
 mov.l #${hook+12:X},r0
 jmp @r0
 nop
 lits
 cnop 0,4
ClipOffsets: dc.w {','.join('$%X'%v for v in offsets)}
 cnop 0,4
'''
    stem = args.output.with_suffix('')
    payload, _ = assemble(stem, source)
    end = size + len(payload)
    assert end <= 0x3f200 and end % 4 == 0, (size, len(payload))
    assert raw[0xa0000+size:0xa0000+end] == b'\xff' * len(payload)
    # Match the stolen six-instruction prefix before patching. Literal fields
    # are assembler-dependent; validate all fixed opcode bits and operands.
    site = 0xa0000 + (hook & 0x3ffff)
    words = struct.unpack_from('>6H', raw, site)
    assert words[0] & 0xff00 == 0xd300 and words[1:3] == (0x6211, 0x8536)
    assert words[3] & 0xff00 == 0x9400 and words[4:] == (0x2049, 0x3208), words
    out = bytearray(raw)
    out[site:site+12] = bytes.fromhex('d001402b00090009') + struct.pack('>I', start)
    out[0xa0000+size:0xa0000+end] = payload
    struct.pack_into('>I', out, 0x3dc, end)
    struct.pack_into('>H', out, 0x18e, sum(struct.unpack('>%dH'%((len(out)-512)//2),out[512:])) & 65535)
    args.output.write_bytes(out)
    result = dict(base=str(args.rom), base_sha256=hashlib.sha256(raw).hexdigest(),
                  sha256=hashlib.sha256(out).hexdigest(), hook=hex(hook),
                  shared_old_size=size, shared_new_size=end, clip_offsets=offsets,
                  sources_and_private_banks_unchanged=True, diagnostic_only=True,
                  profiling_requires_updated_shared_end=True)
    args.output.with_suffix('.json').write_text(json.dumps(result,indent=2))
    print(json.dumps(result))

if __name__ == '__main__':
    main()
