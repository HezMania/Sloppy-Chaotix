from pathlib import Path
p=Path('_inc/World Objects.asm');s=p.read_text().replace('World_CabinetPhaseB: equ $FFFF9FAB','World_CabinetPhaseB: equ $FFFF9FAB\nWorld_CabinetPaletteActive: equ $FFFF9FAC\nWorld_CabinetPaletteOwner: equ $FFFF9FAE');s=s.replace('World_ClawTop:\n bsr.w World_ChildParent\n bne.w World_Delete','''World_ClawTop:
 bsr.w World_ChildParent
 beq.w @valid
 cmpa.w (World_CabinetPaletteOwner).w,a0
 bne.w World_Delete
 clr.b (World_CabinetPaletteActive).w
 clr.w (World_CabinetPaletteOwner).w
 bra.w World_Delete
@valid:
 move.w a0,(World_CabinetPaletteOwner).w
 move.b #1,(World_CabinetPaletteActive).w''');p.write_text(s)
p=Path('tools/audit_world_objects.py');s=p.read_text();a=s.index("combi_catcher=dict(");b=s.index(",child_programs=",a);s=s[:a]+'''combi_catcher=dict(placed_controller_subtype='0x48',position=[1712,64],engine_adaptation='Decorative original inactive machine only, by explicit user request; no capture, character selection, prize grid or interactive effects.',original_idle_closure={'40':'Native MD topmount9BE8CA and four independent32X palette clocks9BC5D2','44':'Rawbank91 frame0, inverseY128, original16px cord','5C':'Rawbank91 frame2 following the claw','70':'Rawbank88 frame1 blinking arrow, suppressed by source partner-acquired flag'},inactive_motion='Static original idle claw pose0 at1712,64; original4px oscillation requires interactive controller state8 and is excluded.',cabinet_ring_cost=0,cost_evidence='No ring deductions in8A749C..8A9BE2; separate10-ring rubber-band recall891B72 explicitly exempts WorldEntrance7/0.')'''+s[b:];a=s.index("adaptations=[");s=s[:a]+'''adaptations=['Keep original roulette and five-zone stage progression.','Completed-zone final boss transfer is excluded; replay/reset completed attractions.','Combi-Catcher is purely decorative, retaining the actual original inactive machine closure and palette animation.','Source roulette-only music cues1B/29 are omitted; retain the current World Entrance music.'])
folder=ROOT/'exports/World Entrance';folder.mkdir(exist_ok=True);(folder/'object-audit.json').write_text(json.dumps(result,indent=2)+'\\n');print('Audited',len(rows),'original World Entrance placements')
''';p.write_text(s)
