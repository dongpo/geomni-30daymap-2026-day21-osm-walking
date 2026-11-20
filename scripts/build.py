import osmium,json,hashlib,time,collections
from pathlib import Path
from shapely.geometry import LineString
p=Path(__file__).resolve().parents[1];start=time.perf_counter();features=[];counts=collections.Counter();invalid=[]
class H(osmium.SimpleHandler):
 def node(self,n):
  if n.tags.get('highway')!='crossing':return
  props=dict(n.tags);features.append({'id':'node/'+str(n.id),'kind':'crossing','xy':[round(n.location.lon,6),round(n.location.lat,6)],'tags':props,'date':str(n.timestamp)});counts['crossing']+=1
 def way(self,w):
  h=w.tags.get('highway');walk=h in ['footway','pedestrian','steps'];road=h in ['primary','secondary','tertiary','unclassified','residential','living_street']
  if not (walk or road):return
  try:coords=[(n.lon,n.lat) for n in w.nodes]
  except osmium.InvalidLocationError:invalid.append(w.id);return
  if len(coords)<2:invalid.append(w.id);return
  tags=dict(w.tags);related=any(k=='sidewalk' or k.startswith('sidewalk:') for k in tags)
  kind='walk' if walk else 'tagged' if related else 'unknown'
  ls=LineString(coords);simple=ls.simplify(.00002,preserve_topology=True);xy=[[round(x,6),round(y,6)]for x,y in simple.coords]
  features.append({'id':'way/'+str(w.id),'kind':kind,'xy':xy,'bbox':list(ls.bounds),'tags':tags,'date':str(w.timestamp)});counts[kind]+=1
H().apply_file(str(p/'source/walking.osm.pbf'),locations=True)
# Smaller storage: retain cartographically relevant tags, original PBF keeps complete tags.
for f in features:f['tags']={k:v for k,v in f['tags'].items() if k in ['name','highway','footway','foot','access','surface','smoothness','width','lit','wheelchair','tactile_paving','crossing','crossing:signals','kerb','bridge','tunnel','level','incline','sidewalk','area'] or k.startswith('sidewalk:')}
co=json.load(open(p/'source/counties.geojson'))
d={'features':features,'counts':dict(counts),'boundary':co,'snapshot':'2026-11-09T21:22:17Z'}
(p/'data.js').write_text('const D='+json.dumps(d,ensure_ascii=False,separators=(',',':'))+';')
(p/'evidence/qa.json').write_text(json.dumps({'counts':dict(counts),'total_features':len(features),'unique_ids':len(set(f['id']for f in features)),'invalid_geometry':invalid,'elapsed_seconds':time.perf_counter()-start,'source_sha256':hashlib.sha256((p/'source/walking.osm.pbf').read_bytes()).hexdigest()},indent=2))
assert len(features)==len(set(f['id']for f in features));assert not invalid
print(counts,time.perf_counter()-start)
