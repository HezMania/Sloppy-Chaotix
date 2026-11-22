from pathlib import Path
s=Path('../chaotix-master/src/main.asm').read_text().splitlines()
for i in range(68800,73850):
 if ('camera_x' in s[i]or'cam_x_target' in s[i])and('lea' in s[i]or'move.w' in s[i]):
  print('\n'+str(i+1)+': '+'\n'.join(s[max(i-2,68800):i+9]))
