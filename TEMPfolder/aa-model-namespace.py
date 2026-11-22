from pathlib import Path
counts={'008':1,'140':5,'178':1,'01C':1,'034':2,'038':3,'03C':1,'044':1,'050':9,'04C':1,'174':1,'280':4,'284':2,'28C':8,'290':3,'2F0':8,'2F4':8,'148':2,'14C':2,'150':2,'154':2,'23C':2,'240':2,'244':2,'248':2,'004':1,'00C':1,'000':1,'24C':1}
lines=[];n=0
for kind,count in counts.items():
 for pose in range(count):lines.append(f'AA_Frame_{kind}_{pose}: equ {n}');n+=1
lines.append(f'AA_Frame_Count: equ {n}')
Path('32x/generated/aa-object-ids.asm').write_text('\n'.join(lines)+'\n');Path('exports/Amazing Arena/proposed-model-contract.json').write_text(__import__('json').dumps(dict(counts=counts,total=n),indent=2))
print(n)
