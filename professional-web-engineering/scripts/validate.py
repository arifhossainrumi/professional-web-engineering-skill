"""Validate an installed or exported skill without network, imports from a website, or project writes."""
import argparse
import hashlib
import json
import math
import re
import sys
from pathlib import Path
sys.dont_write_bytecode=True
from contrast import ratio
from context import render

ROOT=Path(__file__).resolve().parent.parent
def check(ok,msg):
    if not ok:
        raise ValueError(msg)

NAME='professional-web-engineering'
VERSION='1.2.1'

def metadata_text(value, label, limit=None, *, multiline=False):
    check(isinstance(value, str) and value.strip(), f'{label} must be a nonempty string')
    text=value.replace('\n','').replace('\t','') if multiline else value
    check(text.isprintable() and (limit is None or len(value)<=limit),
          f'invalid {label}')
    return value


def portable_metadata(header, agent):
    # Keep the canonical, dependency-free release format.
    version=re.escape(VERSION)
    check(ROOT.name==NAME or (ROOT.parent.name==NAME and
        re.fullmatch('v?'+version,ROOT.name)), 'unexpected portable skill directory')
    fields=re.fullmatch(r'name: ([a-z0-9-]+)\ndescription: ("[^\n]+")',header)
    check(fields and fields[1]==NAME,'invalid frontmatter or name')
    metadata_text(json.loads(fields[2]),'description',1024)
    rows=agent.splitlines()
    check(len(rows)==4 and rows[0]=='interface:','invalid portable interface')
    for line,key in zip(rows[1:],('display_name','short_description','default_prompt')):
        prefix='  '+key+': '
        check(line.startswith(prefix),'missing '+key)
        value=metadata_text(json.loads(line[len(prefix):]),key,1024)
        if key=='short_description':
            check(25<=len(value)<=64,'short description length')
        if key=='default_prompt':
            check(re.search(r'\$'+NAME+r'(?![\w-])',value),'wrong skill invocation')


def host_managed_metadata(header, agent):
    try:
        import yaml
    except ImportError as exc:
        raise ValueError('--host-managed requires PyYAML in the validation environment') from exc

    class MetadataLoader(yaml.SafeLoader):
        def construct_mapping(self, node, deep=False):
            # Do not silently overwrite duplicate YAML keys or expand merge keys.
            result={}
            for key_node,value_node in node.value:
                key=self.construct_object(key_node,deep=deep)
                check(isinstance(key,str) and key,'YAML mapping keys must be strings')
                check(key not in result,f'duplicate YAML key: {key}')
                result[key]=self.construct_object(value_node,deep=deep)
            return result

    # Match true/false policy booleans without YAML 1.1's yes/no/on/off coercion.
    bool_tag='tag:yaml.org,2002:bool'
    MetadataLoader.yaml_implicit_resolvers={
        key:[rule for rule in rules if rule[0]!=bool_tag]
        for key,rules in yaml.SafeLoader.yaml_implicit_resolvers.items()
    }
    MetadataLoader.add_implicit_resolver(
        bool_tag,re.compile(r'^(?:true|True|TRUE|false|False|FALSE)$'),'tTfF')
    def boolean(loader,node):
        raw=loader.construct_scalar(node)
        check(raw.lower() in {'true','false'},'invalid YAML boolean')
        return raw.lower()=='true'

    MetadataLoader.add_constructor(bool_tag,boolean)

    def load_mapping(source,label):
        try:
            value=yaml.load(source,Loader=MetadataLoader)
        except yaml.YAMLError as exc:
            mark=getattr(exc,'problem_mark',None)
            location=f' at line {mark.line+1}, column {mark.column+1}' if mark else ''
            raise ValueError(f'malformed {label} YAML{location}') from exc
        check(isinstance(value,dict),f'{label} must be a mapping')
        return value

    def mapping(value,label,allowed):
        check(isinstance(value,dict),f'{label} must be a mapping')
        unexpected=value.keys()-allowed
        check(not unexpected,f'unsupported {label} keys: {", ".join(sorted(unexpected))}')
        return value

    # Pin identity to the package's frontmatter and release version, independent
    # of the host's generated directory, display name or invocation label.
    fields=load_mapping(header,'SKILL.md frontmatter')
    check(fields.get('name')==NAME,'invalid skill name in frontmatter')
    metadata_text(fields.get('description'),'description',1024,multiline=True)
    for key,limit in (('license',None),('compatibility',500),('allowed-tools',None)):
        if key in fields:
            metadata_text(fields[key],key,limit)
    if 'metadata' in fields:
        extra=fields['metadata']
        check(isinstance(extra,dict) and all(isinstance(v,str) for v in extra.values()),
              'frontmatter metadata must map strings to strings')
        check(extra.get('version',VERSION)==VERSION,'frontmatter metadata version mismatch')

    config=mapping(load_mapping(agent,'agents/openai.yaml'),'agent metadata',
                   {'interface','policy','dependencies'})
    if 'interface' in config:
        interface=mapping(config['interface'],'interface',{'display_name','short_description',
            'default_prompt','icon_small','icon_large','brand_color'})
        for key,value in interface.items():
            value=metadata_text(value,f'interface.{key}',multiline=(key=='default_prompt'))
            if key=='brand_color':
                check(re.fullmatch(r'#[0-9A-Fa-f]{6}',value),'invalid interface.brand_color')
            if key in {'icon_small','icon_large'}:
                icon=Path(value)
                check(not icon.anchor,f'interface.{key} must be relative to the skill')
                target=(ROOT/icon).resolve()
                check(ROOT in target.parents and target.is_file(),
                      f'interface.{key} must refer to a file within the skill')
    if 'policy' in config:
        policy=mapping(config['policy'],'policy',{'allow_implicit_invocation','products'})
        if 'products' in policy:
            products=policy['products']
            check(isinstance(products,list) and bool(products) and
                  all(isinstance(item,str) and re.fullmatch(r'[a-z][a-z0-9_-]*',item)
                      for item in products),'policy.products must be a nonempty list of product identifiers')
            check(len(products)==len(set(products)), 'duplicate policy.products identifier')
        if 'allow_implicit_invocation' in policy:
            check(type(policy['allow_implicit_invocation']) is bool,
                  'policy.allow_implicit_invocation must be a boolean')
    if 'dependencies' in config:
        deps=mapping(config['dependencies'],'dependencies',{'tools'})
        tools=deps.get('tools')
        check(isinstance(tools,list),'dependencies.tools must be a sequence')
        for tool in tools:
            entry=mapping(tool,'tool dependency',{'type','value','description','transport','url'})
            check(entry.get('type')=='mcp','unsupported tool dependency type')
            check('value' in entry,'missing tool dependency value')
            for key,value in entry.items():
                metadata_text(value,f'tool dependency {key}')


def metadata(main, host_managed):
    frontmatter=re.match(r'\A---\n(.*?)\n---\n',main,re.S)
    check(frontmatter,'missing or malformed frontmatter')
    body=main[frontmatter.end():]
    versions=re.findall(r'^\s*Version\s+([^\s]+)',body,re.M|re.I)
    check(versions==[VERSION+'.'],'missing, wrong or duplicate version')
    agent=(ROOT/'agents/openai.yaml').read_text(encoding='utf-8-sig' if host_managed else 'utf-8')
    if host_managed:
        host_managed_metadata(frontmatter[1],agent)
    else:
        portable_metadata(frontmatter[1],agent)

def verify_content():
    # Fingerprints protect against accidental loss, not malicious replacements.
    expected=json.loads((ROOT/'scripts/content.json').read_text(encoding='utf8'))
    paths={p.relative_to(ROOT).as_posix() for folder in ('references','assets','scripts')
           for p in (ROOT/folder).iterdir()
           if p.suffix in {'.md','.cjs','.py','.html'}}
    paths.add('SKILL.md')
    check(set(expected)==paths,'content inventory changed')
    for path in sorted(paths):
        data=(ROOT/path).read_text(encoding='utf-8-sig')
        if path=='SKILL.md':
            data=data.split('\n---\n',1)[1]
        digest=hashlib.sha256(data.strip().encode()).hexdigest()
        check(expected[path]==digest,'reviewed content changed: '+path)

def run(host_managed=False):
    main=(ROOT/'SKILL.md').read_text(encoding='utf-8-sig' if host_managed else 'utf-8')
    metadata(main,host_managed)
    verify_content()
    check(len(main.split())<=500,'review growth of core instructions')
    register=(ROOT/'references/source-register.md').read_text(encoding='utf8')
    ids=re.findall(r'^\| (?!ID )([A-Z0-9]+) \|',register,re.M)
    check(len(ids)==len(set(ids))>=42,'duplicate or missing sources')
    check(all('https://' in row for row in register.splitlines() if re.match(r'^\| [A-Z0-9]+ \|',row) and not row.startswith('| ID |')),'missing source URL')
    modules=sorted((ROOT/'references').glob('[0-9][0-9]-*.md'))
    check([p.name[:2] for p in modules]==[f'{i:02}' for i in range(1,25)],'module numbering')
    used=set()
    for p in modules:
        body=p.read_text(encoding='utf8')
        links=set(re.findall(r'\[([A-Z0-9]+)\]',body))
        check(links and links<=set(ids),'source mapping '+p.name)
        used.update(links)
    check(used==set(ids),'unused or missing sources '+repr(used^set(ids)))
    check(all(p.read_text(encoding='utf8').startswith('# '+p.name[:2]+' · ') for p in modules),'module identity')
    assets=list((ROOT/'assets').glob('*.md'))
    check({p.stem for p in assets}=={'project-brief','design-contract','architecture-decision','release-checklist','test-plan','evidence','threat-model','privacy','assurance','payment'},'template set')
    routes=re.findall(r'\[[^\]]+\]\(([^)]+)\)',main)
    check('references/source-register.md' in routes and 'scripts/project-quality-checks.cjs' in routes,'missing route')
    check('references/advanced.md' in routes,'missing advanced route')
    advanced=(ROOT/'references/advanced.md').read_text(encoding='utf8')
    advanced=re.sub(r'\]\(\.\./assets/','](assets/',advanced)
    advanced=re.sub(r'\]\(([0-9]{2}-)',r'](references/\1',advanced)
    routes+=re.findall(r'\[[^\]]+\]\(([^)]+)\)',advanced)
    for i,p in enumerate(modules,1):
        check(re.findall(r'\['+f'{i:02}'+r' [^\]]+\]\(([^)]+)\)',main+advanced)==[p.relative_to(ROOT).as_posix()],'wrong module target')
    for p in modules+assets:
        check(p.relative_to(ROOT).as_posix() in routes and p.read_text(encoding='utf8').strip(),'unrouted '+p.name)
    for p in ROOT.rglob('*.md'):
        source=p.read_text(encoding='utf8')
        for ref in re.findall(r'\]\(([^)]+)\)',source):
            if ref.startswith('https://'):
                continue
            check(ref in {f.relative_to(p.parent).as_posix() for f in p.parent.rglob('*') if f.is_file()} or (p==ROOT/'references/advanced.md' and ref in {'../assets/'+a.name for a in assets}),'case or path mismatch '+ref)
            dest=(p.parent/ref).resolve()
            check(ROOT in dest.parents and dest.is_file(),'unresolved '+ref)
    for name in ['scripts/contrast.py','scripts/test-browser.py','scripts/project-quality-checks.cjs','agents/openai.yaml','scripts/quality.py','scripts/test-domain.py','scripts/journey.spec.cjs','scripts/visual.html']:
        check((ROOT/name).is_file() and (ROOT/name).stat().st_size,name)
    for color,expected in [('#000000',21),('#ffffff',1),('#777777',4.47809),('#767676',4.54222)]:
        check(math.isclose(ratio(color,'#ffffff'),expected,abs_tol=.0001),'bad ratio '+color)
        check(ratio(color,'#ffffff')==ratio('#ffffff',color),'asymmetry')
    for bad in ('#fff','#123456ff','transparent','#G00000'):
        try:
            ratio(bad,'#ffffff')
        except ValueError:
            continue
        raise ValueError('invalid color accepted')
    small=render([],[])
    check(small.count('## File ')==1 and '# 03 ·' not in small,'core-only routing')
    design=render([3,4,5,3],['design-contract'])
    check(design.count('## File ')==5 and '# 03 ·' in design and '# 08 ·' not in design,'duplicate or irrelevant content')
    release=render([9,10,12,13],['release-checklist'])
    check(release.count('## File ')==6 and '# 03 ·' not in release and '# 12 ·' in release,'release routing')
    print(f'PASS offline structure, reviewed content and helper cases: {len(modules)} modules, {len(assets)} templates, {len(ids)} source groups, links, core budget and contrast cases')
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--host-managed',action='store_true',
                        help='Validate a host-assigned directory and supported YAML fields (requires PyYAML)')
    args=parser.parse_args()
    try:
        run(args.host_managed)
    except (ValueError,OSError,RuntimeError) as exc:
        print(f'FAIL {exc}',file=sys.stderr)
        sys.exit(1)
