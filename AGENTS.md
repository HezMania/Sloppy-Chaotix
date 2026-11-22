# Rendering policy

Sonic Engine is the working project. The neighboring disassemblies are reference material.

When porting a Chaotix object, check which hardware originally rendered it. If it was a 32X object, implement its rendering on the 32X immediately, retaining its original sprite shapes and RGB555 colors. Reuse existing equivalent gameplay logic where appropriate; do not first replace its artwork with native Mega Drive sprites or fit its colors to a level palette.

Preserve NTSC gameplay update speed and synchronized presentation. Validate changes with the 32X player, object, HUD and slope timing checks, plus tests for the affected level. Test the busy cases introduced by the port. A successful build alone is insufficient evidence of full-speed gameplay; do not weaken timing thresholds to make a port pass.

Assets must be resident in SDRAM during gameplay. Level-transition loading or bank switching is acceptable; avoid per-frame cartridge transfers that contend with the 68000 and sound driver. Document palette and memory ownership when adding a render bank.

# Artwork policy

Use supplied artwork, reference-game assets, or existing defaults. Do not create custom graphics or lettering to fill missing assets. Ask the user for missing graphics when an existing default is unsuitable.

# Completion reporting

After each request, include a concise list of the tests performed in the completion message. Distinguish build checks, gameplay checks and performance checks, and identify any failures or areas not verified. Do not report a successful build alone as proof of gameplay correctness or NTSC speed.

# Test selection

Before performing any tests, list the proposed tests and wait for the user to choose which ones to run. Run only the selected tests; do not automatically run the full suite or add further tests without the user's selection. This selection requirement also applies to the validation checks described in the rendering policy above. Report any checks that were not selected as unverified.
