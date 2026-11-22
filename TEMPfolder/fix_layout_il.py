from pathlib import Path
p=Path('TEMPfolder/dump_s3k_layout.ps1');s=p.read_text();lines=s.splitlines();lines[1]="$type=[SonicRetro.SonLVL.API.S3K.Layout];$method=($type.GetMethods()|Where-Object {$_.Name -eq 'ReadLayout' -and $_.GetParameters()[0].ParameterType -eq [byte[]]}|Select-Object -First 1);$bytes=$method.GetMethodBody().GetILAsByteArray();$ops=@{}";p.write_text('\n'.join(lines))
