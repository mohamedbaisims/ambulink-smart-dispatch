import csv
import json
from dataclasses import asdict
from dispatch import ROOT, load, baseline, optimize, metrics

def main():
    fleet,calls=load()
    results={'Glouton':baseline(fleet,calls),'Optimisation':optimize(fleet,calls)}
    out=ROOT/'results'
    out.mkdir(exist_ok=True)
    stats={name:metrics(ms) for name,ms in results.items()}
    for name,ms in results.items():
        with (out/(name.lower()+'.csv')).open('w',newline='',encoding='utf-8') as f:
            writer=csv.DictWriter(f,fieldnames=asdict(ms[0]).keys())
            writer.writeheader()
            writer.writerows(asdict(m) for m in ms)
    (out/'metrics.json').write_text(json.dumps(stats,indent=2))
    payload=json.dumps({'fleet':[asdict(a) for a in fleet],'calls':[asdict(c) for c in calls],
                        'results':{k:[asdict(m) for m in v] for k,v in results.items()},'stats':stats})
    template=(ROOT/'map_template.html').read_text(encoding='utf-8')
    (out/'carte.html').write_text(template.replace('__DATA__',payload),encoding='utf-8')
    print(json.dumps(stats,indent=2))

if __name__=='__main__':
    main()
