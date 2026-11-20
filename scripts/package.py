from pathlib import Path
import json
p=Path(__file__).resolve().parents[1]
d=json.loads((p/'data.js').read_text()[8:-1]);f=d.pop('features');d['features']=[]
(p/'data').mkdir(exist_ok=True)
(p/'data/base.js').write_text('const D='+json.dumps(d,ensure_ascii=False,separators=(',',':'))+';')
for i in range(0,len(f),10000):
 (p/f'data/features-{i//10000:02}.js').write_text('D.features.push(...'+json.dumps(f[i:i+10000],ensure_ascii=False,separators=(',',':'))+');')
