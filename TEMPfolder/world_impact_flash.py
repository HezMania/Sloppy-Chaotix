from pathlib import Path
p=Path('_inc/World Objects.asm');s=p.read_text();a=s.index('World_Announcement:\n');b=s.index('World_ReplaySign:',a);s=s[:a]+r'''World_Announcement:
 ; Original mode3/lowbank5 procedural flash: native source probes show a
 ; full source-index5 fill, not the style2/3 checker suggested by its fields.
 tst.b obRoutine(a0)
 bne.w @tick
 bsr.w World_Init
 moveq #WORLD_Frame_Flash,d0
 bsr.w World_SetFrame
 move.b #160,obActWid(a0)
 move.w #4,$2E(a0)
 move.w #1,$30(a0)
@tick:
 bclr #7,obRender(a0)
 subq.w #1,$2E(a0)
 bne.w @done
 move.w #4,$2E(a0)
 subq.w #1,$30(a0)
 bcs.w World_Delete
 move.w (v_screenposx).w,obX(a0)
 move.w (v_screenposy).w,obY(a0)
 addi.w #112,obY(a0)
 bra.w World_Draw
@done:rts
'''+s[b:];s=s.replace(' sfx sfx_Bumper,0,0,0\n bsr.w World_Capture',''' sfx sfx_Bumper,0,0,0
 moveq #$80,d0
 bsr.w World_SpawnProgram
 bsr.w World_Capture''');p.write_text(s)
