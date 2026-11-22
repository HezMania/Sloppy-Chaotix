# Sonic Engine editor support

Open `SonLVL.ini` or `SonLVL.rev00.ini` in the parent folder. Restart SonLVL
after updating these files so its compiled definitions and object list reload.

`Formats.cs` reads the engine's six-byte object placements with 13-bit Y
coordinates and the existing flip, remember-state and subtype bits. It also
reads the extended S3K-style layout row tables used by Amazing Arena and
Chaotix Techno Tower. Unchanged saves preserve the original bytes, row
pointers and padding. Editing a shared layout row separates its data when
necessary. Resized layouts must fit the existing 4 KB runtime layout buffer.

`Objects.cs` supplies previews for the shared objects and ported Chaotix
objects, including source-shaped enemies, springs, monitors, checkpoints,
ring groups and subtype-dependent World Entrance programs. Invisible control
objects and hull collision regions have editor-only outlined markers. The
unused GHZ bonus-ring placement is explicitly marked as disabled; this does
not enable bonus stages or change the runtime object handler.

`Previews/*.spr` contain original-source shapes and RGB555 pixels, not new
runtime art. Each has a little-endian signed X/Y origin, unsigned width and
height (eight header bytes), followed by little-endian RGB555 pixels. Zero is
transparent; bit 15 marks an opaque pixel. The standard SonLVL Sprite API is
indexed, so previews are displayed using the nearest colors in the current
editor palette. Full 32X colors remain in these source previews and in the
game's existing render banks. No game palette or SDRAM allocation changes.

Regenerate previews and generated definitions with:

```
python tools/build_sonlvl_objects.py
```

Both game build scripts run this after the existing editor-section producers.
Generated definitions use separate type names to avoid simultaneous writes
to the same SonLVL compiler cache file during parallel initialization.

Validation uses the installed SonLVL API:

```
powershell -NoProfile -STA -File tools/audit_sonlvl_objects.ps1
powershell -NoProfile -STA -File tools/test_sonlvl_roundtrip.ps1
powershell -NoProfile -STA -File tools/test_sonlvl_previews.ps1
```

The audit rejects load errors, failed object initialization, undefined placed
IDs and name-only definitions. Round-trip checks never save into the actual
level or object files. Their output and ROM identity checks are recorded in
`32x/generated/sonlvl-final-verification.json`.
