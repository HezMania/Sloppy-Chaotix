from pathlib import Path
p=Path('tools/test_combi_cleanup.py');s=p.read_text().replace('jaw_bad=[];closing=[];opening=[];', 'jaw_bad=[];closing=[];opening=[];right_phases=[];previous_phase=[0];')
s=s.replace("  if phase!=rp:jaw_bad.append((state,phase,rp))", "  if phase!=rp and not(phase!=previous_phase[0]and rp==previous_phase[0]):jaw_bad.append((state,phase,rp))\n  previous_phase[0]=phase\n  if not right_phases or right_phases[-1]!=rp:right_phases.append(rp)")
s=s.replace("closing_phases=closing,opening_phases=opening,", "closing_phases=closing,opening_phases=opening,right_jaw_phases=right_phases,sampling_note='Ignore only a single in-flight native object-update transition; require catch-up on the next sample',")
p.write_text(s)
