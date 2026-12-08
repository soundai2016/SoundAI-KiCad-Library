#!/usr/bin/env python3
"""Static cross-check of released library against the supplied reference CSVs."""
import argparse, csv, hashlib, json, math, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def parse(path):
    tokens = re.findall(r'"(?:\\.|[^"\\])*"|[()]|[^\s()"]+', path.read_text(encoding='utf-8'))
    stack=[]; result=None
    for t in tokens:
        if t=='(':
            node=[]
            if stack: stack[-1].append(node)
            else:
                assert result is None
                result=node
            stack.append(node)
        elif t==')': stack.pop()
        else: stack[-1].append(json.loads(t) if t.startswith('"') else t)
    assert not stack and result
    return result
def children(n,k): return [x for x in n if isinstance(x,list) and x and x[0]==k]
def one(n,k):
    a=children(n,k); assert len(a)==1,(k,len(a)); return a[0]
def rows(path):
    with path.open(encoding='utf-8-sig',newline='') as f: return list(csv.DictReader(f))
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--step',action='store_true'); ap.add_argument('--report',type=Path); args=ap.parse_args()
    sym=parse(ROOT/'symbols/SoundAI.kicad_sym'); dev=one(sym,'symbol'); assert dev[1]=='SAI101C01'
    pins=[p for unit in children(dev,'symbol') for p in children(unit,'pin')]
    actual={int(one(p,'number')[1]):(one(p,'name')[1],p[1]) for p in pins}
    expected={int(x['Pin']):(x['Signal / alternate function'],x['KiCad electrical type']) for x in rows(ROOT/'reference/SAI101C01_Pin_Map.csv')}
    assert len(pins)==49 and actual==expected and set(actual)==set(range(1,50))
    assert actual[26]==('NC','no_connect') and actual[49]==('GND_EP','power_in')
    endpoints=[tuple(one(p,'at')[1:3]) for p in pins]; assert len(set(endpoints))==49
    fp_path=next((ROOT/'footprints/SoundAI.pretty').glob('*.kicad_mod')); fp=parse(fp_path); assert fp[1]==fp_path.stem
    props={p[1]:p[2] for p in children(dev,'property')}; assert props['Footprint']=='SoundAI:'+fp_path.stem
    pads=children(fp,'pad'); copper={}; paste=[]
    for p in pads:
        assert p[2:4]==['smd','rect']
        at=one(p,'at'); size=one(p,'size'); assert len(at)==3
        geom=tuple(map(float,at[1:]+size[1:])); layers=set(one(p,'layers')[1:]);
        if p[1]:
            num=int(p[1]); assert num not in copper; copper[num]=geom
            assert layers==({'F.Cu','F.Mask','F.Paste'} if num!=49 else {'F.Cu','F.Mask'})
        else:
            assert layers=={'F.Paste'}; paste.append(geom)
    ref=rows(ROOT/'reference/SAI101C01_Land_Pattern_mm.csv'); refc={}; refp=[]
    for row in ref:
        g=tuple(float(row[k]) for k in ['Center X mm','Center Y mm (down)','Width X mm','Height Y mm']); n=row['Feature']
        if n.startswith('Pad '): refc[int(n.split()[-1])]=g
        else: refp.append(g)
    assert len(copper)==49 and copper==refc and len(paste)==9 and sorted(paste)==sorted(refp)
    assert copper[1]==(-2.95,-2.2,0.7,0.2) and copper[49]==(0.,0.,4.4,4.4)
    coverage=round(sum(x[2]*x[3] for x in paste)/(4.4**2)*100,6); assert coverage==56.25
    model=one(fp,'model'); modelpath=ROOT/model[1].removeprefix('${SOUNDAI_KICAD_DIR}/'); assert modelpath.exists() and modelpath.stem==fp_path.stem
    for k,v in [('offset',[0,0,0]),('rotate',[0,0,0]),('scale',[1,1,1])]: assert list(map(float,one(one(model,k),'xyz')[1:]))==v
    manifest=json.loads((ROOT/'reference/source_manifest.json').read_text())['original_files']; assert sha(modelpath)==manifest['3D/'+modelpath.name]
    for folder in ['datasheets','reference']:
        for p in (ROOT/folder).glob('*'):
            if p.suffix in ['.csv','.pdf']: assert sha(p)==manifest['Reference/'+p.name]
    result={'static_checks':'PASS','pins':len(pins),'copper_pads':len(copper),'pin_names_and_types_match_csv':True,'unique_pin_endpoints':True,'pad_geometry_and_layers_match_csv':True,'ep_paste_apertures':len(paste),'ep_paste_coverage_percent':coverage,'model_path_and_transform':'PASS','source_step_pdf_csv_hashes':'PASS','native_kicad_gui_erc_drc_gerber_assembly':'NOT_RUN','step_geometry':'NOT_RUN'}
    if args.step:
        import cadquery as cq
        s=cq.importers.importStep(str(modelpath)).val(); b=s.BoundingBox(); dims=[b.xlen,b.ylen,b.zlen]; assert s.isValid() and all(abs(a-b)<1e-5 for a,b in zip(dims,[6,6,.55])) and abs(b.zmin)<1e-5
        terminals=[]; ep=[]
        for solid in s.Solids():
            q=solid.BoundingBox()
            if abs(q.zmin)>1e-5: continue
            if sorted([round(q.xlen,3),round(q.ylen,3)])==[.2,.4]: terminals.append(q)
            if abs(q.xlen-4.4)<1e-5 and abs(q.ylen-4.4)<1e-5: ep.append(q)
        assert len(terminals)==48 and len(ep)==1
        for n,(x,y,w,h) in copper.items():
            if n==49: continue
            hits=[q for q in terminals if abs(q.center.x-x)<=.151 and abs(q.center.y+y)<=.151 and q.xmin>=x-w/2-1e-5 and q.xmax<=x+w/2+1e-5 and -q.ymax>=y-h/2-1e-5 and -q.ymin<=y+h/2+1e-5]
            assert len(hits)==1,n
        assert abs(ep[0].center.x)<1e-5 and abs(ep[0].center.y)<1e-5
        result.update(step_geometry='PASS',step_dimensions_mm=[round(v,5) for v in dims],step_zmin_mm=round(b.zmin,5),step_solids=len(s.Solids()),step_terminals_aligned=48,step_ep_aligned=True)
    out=json.dumps(result,indent=2)+'\n'; print(out,end='');
    if args.report: args.report.write_text(out,encoding='utf-8')
if __name__=='__main__': main()
