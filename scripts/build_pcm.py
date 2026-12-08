#!/usr/bin/env python3
import argparse, json, re, zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser(); p.add_argument('--license',required=True,help='Approved PCM-compatible license identifier'); p.add_argument('--license-file',required=True,type=Path,help='Approved license text'); p.add_argument('--identifier',required=True,help='Verified reverse DNS package identifier'); p.add_argument('--homepage',required=True,help='Verified public repository URL'); p.add_argument('--nickname-prefix',default='PCM_',help='KiCad 8+ default; use empty string if configured without prefix'); p.add_argument('--output',type=Path,default=ROOT/'dist/SoundAI-KiCad-PCM-2.2.0.zip'); a=p.parse_args()
assert a.license.strip() and a.license_file.is_file() and a.license_file.stat().st_size>0
assert re.fullmatch(r'[A-Za-z][A-Za-z0-9.-]{0,48}[A-Za-z0-9]',a.identifier) and '.' in a.identifier
assert a.homepage.startswith('https://') and not any(x in a.homepage for x in ['YOUR','<','>'])
assert re.fullmatch(r'[A-Za-z0-9_-]*',a.nickname_prefix)
meta={'$schema':'https://go.kicad.org/pcm/schemas/v1','name':'SoundAI KiCad Library','description':'SoundAI acoustic sensing processor symbols, footprints and STEP models.','description_full':'Multichannel acoustic sensing processor symbols, PCB footprints and STEP models.','identifier':a.identifier,'type':'library','author':{'name':'SoundAI Microchips Limited'},'license':a.license,'resources':{'homepage':a.homepage},'versions':[{'version':'2.2.0','status':'testing','kicad_version':'8.0'}]}
a.output.parent.mkdir(parents=True,exist_ok=True)
with zipfile.ZipFile(a.output,'w',zipfile.ZIP_DEFLATED) as z:
    z.writestr('metadata.json',json.dumps(meta,indent=2)+'\n')
    z.writestr('resources/LICENSE.txt',a.license_file.read_bytes())
    for folder in ('symbols','footprints','3dmodels'):
        for f in sorted((ROOT/folder).rglob('*')):
            if not f.is_file(): continue
            name=f.relative_to(ROOT).as_posix()
            if f.suffix=='.kicad_sym': z.writestr(name,f.read_text().replace('"SoundAI:','"'+a.nickname_prefix+'SoundAI:'))
            elif f.suffix=='.kicad_mod': z.writestr(name,f.read_text().replace('${SOUNDAI_KICAD_DIR}/3dmodels/','${KICAD8_3RD_PARTY}/3dmodels/'+a.identifier.replace('.','_')+'/'))
            else: z.write(f,name)
with zipfile.ZipFile(a.output) as z: assert z.testzip() is None
print(a.output)
