from pathlib import Path
p=Path('TEMPfolder/ssz-final-render-tests.py');s=p.read_text().replace("('placed','perf')","('placed','placed-live','perf')")
s=s.replace("print(json.dumps(row),flush=True);return row", "print(json.dumps(dict(case=args,passed=row['passed'],metrics={k:report[k] for k in ('gameplay_updates','presented_frames','longest_renderer_hold') if report and k in report})),flush=True);return row")
p.write_text(s)
