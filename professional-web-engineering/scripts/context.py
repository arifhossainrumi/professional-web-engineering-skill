"""Print the portable core plus selected sections for an agent with no skill loader."""
import argparse
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parent.parent
def focused(body,number,topics):
    # Explicit numbers and release routes always win over a partial profile.
    if not topics or number not in (11,24):
        return body
    if number==11:
        lines=body.splitlines()
        keep=set()
        if 'perf' in topics:
            keep.update('1234')
        if 'seo' in topics:
            keep.update('56')
        found=[line for line in lines if line[:1] in keep and line[1:3]=='. ']
        if len(found)!=len(keep):
            raise ValueError('Incomplete module 11 sections')
        return '\n'.join(lines[:3]+found)
    header,*parts=body.split('\n## ')
    keys={'perf':'Performance experiments','seo':'Large catalogs and migrations',
          'ops':'Infrastructure and recovery'}
    selected=[s for s in parts if s.splitlines()[0] in {keys[k] for k in topics}]
    if len(selected)!=len(topics):
        raise ValueError('Incomplete module 24 sections')
    return '\n## '.join([header]+selected)

def render(numbers,templates,profiles=()):
    numbers=list(numbers)
    full=set(numbers)
    topics=set()
    for profile in profiles:
        numbers.extend(PROFILES[profile])
        topics.update(TOPICS.get(profile,()))

    selected=[ROOT/'SKILL.md']
    for number in dict.fromkeys(numbers):
        files=list((ROOT/'references').glob(f'{number:02d}-*.md'))
        if len(files)!=1:
            raise ValueError(f'No unique module for {number}')
        selected.extend(files)
    selected.extend(ROOT/'assets'/f'{name}.md' for name in dict.fromkeys(templates))
    parts=['Use the following selected web engineering instructions for the accompanying task. '
           'Only the listed files were supplied. Do not claim access to other files or tools.']
    for p in selected:
        body=p.read_text(encoding='utf-8').strip()
        if p.parent.name=='references':
            number=int(p.name[:2])
            if number not in full:
                body=focused(body,number,topics)
        parts.append('## File '+p.relative_to(ROOT).as_posix()+'\n\n'+body)
    return '\n\n'.join(parts)+'\n'
RISKS={'access':5,'data':8,'stack':15,'motion':14}
# Explicit change types keep routing deterministic and composable.
PROFILES={
 'component':[4,5,10,22], 'research':[2,3,4,21], 'brand':[3,4,2,21],
 'qa':[10,17], 'automation':[10,18], 'capacity':[10,11,12,13,18,24],
 'identity':[9,10,17,19], 'privacy':[9,20], 'checkout':[8,9,10,17],
 'migration':[8,10,12,17], 'tenant':[6,7,8,9,19,23], 'scale':[6,7,8,23],
 'performance':[11,12,13,24], 'search':[11,12,13,24]
}
TOPICS={'performance':{'perf'},'search':{'seo'},'capacity':{'perf','ops'}}
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('modules',nargs='*',type=int,choices=range(1,25))
    parser.add_argument('--template',action='append',default=[],
                        choices=sorted(p.stem for p in (ROOT/'assets').glob('*.md')))
    parser.add_argument('--release',action='store_true',help='Include release gates and base modules')
    parser.add_argument('--risk',action='append',choices=RISKS,default=[],help='Repeat for applicable release risks')
    parser.add_argument('--profile',action='append',choices=PROFILES,default=[],
                        help='Add a focused reading set. Repeat for combined risks.')
    args=parser.parse_args()
    if args.risk and not args.release:
        parser.error('--risk requires --release')
    if args.release:
        args.modules=[9,10,11,12,13]+[RISKS[k] for k in args.risk]+args.modules
        args.template.append('release-checklist')
    try:
        sys.stdout.buffer.write(render(args.modules,args.template,args.profile).encode('utf-8'))
    except (ValueError,OSError) as exc:
        parser.error(f'Incomplete context, record missing evidence: {exc}')
