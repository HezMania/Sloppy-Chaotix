from pathlib import Path
p=Path('_inc/World Objects.asm');s=p.read_text();a=s.index('World_ShadowActive:\n');b=s.index('\nWorld_Arch:',a);s=s[:a]+'''World_ShadowActive:
 ; The camera-region test is sufficient for every cabinet weather child.
 ; Nighttime is needed only in the initial left region. D0 is scratch.
 cmpi.w #304,(v_screenposx).w
 bhs.w @yes
 move.w (v_world_time).w,d0
 andi.w #6,d0
 cmpi.w #6,d0
 beq.w @yes
 andi #$FE,ccr
 rts
@yes:ori #1,ccr
 rts
'''+s[b:];p.write_text(s)
