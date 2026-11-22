# SonLVL signpost preview and canonical spring Object 04

SonLVL now displays the supplied 32X signpost artwork in every zone. Its preview
is the initial Robotnik-facing sign, at the same (-24,-24) origin as the game.
The game continues to choose the final face from the active leader; editor
subtypes are not repurposed to select a face the runtime would ignore.

All 1,054 standard spring placements in the 129 object-layout files use Object
$04. This converted 15 Legacy Tower Object $02 placements and 36 Green Hill
Object $41 placements (including both GHZ3 revision files). Coordinates, subtypes,
flip flags and persistence bits are unchanged. The Legacy Tower import producer
now emits Object $04, and debug creation constants select Object $04 too.

Object $04 retains the existing zone dispatcher. Legacy Tower delegates to its
original TTZ spring callback, and Green Hill delegates to the existing standard
spring callback. Chaotix zones retain their current original-art wrappers and
source subtype formats. These handlers already share the Sonic 2 collision and
launch implementation. No directions, velocities or artwork were redesigned.
Old table slots $02 and $41 remain hidden compatibility aliases; they are absent
from editor choices and current placements. Other object IDs are not renumbered.

The common SonLVL list provides Object $04 for Green Hill. Legacy Tower has a
separate objTTZ.ini override; each Chaotix zone retains its own Object $04 subtype
previews. World Entrance uses the existing Botanic-style cardinal choices,
matching the current default dispatcher in that zone. Duplicate $02/$41 editor
entries are removed.

## Editor cache handling

An open SonLVL session may lock its old cached definition DLLs. Regenerating the
shared source then caused some old types to fail recompilation and fall back to
an empty generic subtype list. Generated class/cache names now carry a stable
content hash. Changed definitions receive fresh cache filenames, preserving the
open session and avoiding deletion of locked files. Regenerating unchanged data
produces byte-identical definitions and the same class version. Reload the level
in SonLVL to read the new lists and previews.

## Selected verification

User selected Test 1 only: SonLVL previews and definitions.

- Successful 32X build, zero errors; existing empty Island_RasterFine4 warning.
- 18 actual SonLVL API cases: both profiles across nine zone types. Every case
  loads Object $04, its subtype images and placed spring previews; neither old
  spring ID is offered. All load the new 48x56 signpost preview. Code-defined
  springs are checked against accidental generic-definition fallback.
- Exact comparison of all 1,676 opaque signpost preview pixels with the supplied
  PNG converted to RGB555, including the origin and complete post foot.
- All 129 object-layout files checked: 1,054 canonical spring records and no
  Object $02/$41 placements. Reversing just the migrated ID bytes reconstructs
  the original file hashes, proving the other placement bytes were retained.
- Preview/definition generator regeneration is byte stable.

The initial focused check caught a fixture height assumption (55 instead of the
actual 56) and the locked-cache subtype fallback. The final selected checks pass.
Gameplay launches, partner interactions, NTSC timing and the native-only ROM were
not tested/rebuilt in this pass. Editor success and the build are not evidence
of full-speed gameplay.

Reports: generated/spring04-editor-verification.json,
generated/sonlvl-spring-signpost-api.json and
generated/sonlvl-spring-signpost-source.json. Migration inventory:
generated/spring-id-migration.json. Test entry points:
tools/test_sonlvl_spring_signpost.ps1 and
tools/test_sonlvl_spring_signpost_source.py.
