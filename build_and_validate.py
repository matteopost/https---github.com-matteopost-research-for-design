#!/usr/bin/env python3
"""Build standalone, deterministic skill archives and check source contracts (not model behaviour)."""
from pathlib import Path
import hashlib, json, re, zipfile, io
ROOT=Path(__file__).resolve().parent
EXPECTED={
 'academic-paper':(12,8,9),
 'design-oriented-deep-research':(13,6,7),
 'academic-paper-reviewer':(7,3,5),
 'academic-pipeline':(3,10,0),
}
VERSIONS={name: "3.1.0-rc.2" if name=="academic-paper" else "3.1.0-rc.1" for name in EXPECTED}
def require(test, label):
    if not test: raise AssertionError(label)
def package(root):
    buf=io.BytesIO()
    with zipfile.ZipFile(buf,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for p in sorted(x for x in root.rglob('*') if x.is_file()):
            name=f'{root.name}/{p.relative_to(root).as_posix()}'
            info=zipfile.ZipInfo(name,date_time=(1980,1,1,0,0,0))
            info.external_attr=(0o100644<<16)
            info.compress_type=zipfile.ZIP_DEFLATED
            z.writestr(info,p.read_bytes(),compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
    return buf.getvalue()
def main():
    report={}
    for name,(roles,phases,modes) in EXPECTED.items():
        root=ROOT/name; entry=root/'SKILL.md'; text=entry.read_text()
        front=text.split('---',2)[1]
        require(re.search(r'^name: '+re.escape(name)+r'$',front,re.M),f'{name}: name')
        require(f'version: "{VERSIONS[name]}"' in front,f'{name}: version')
        require(len(text.splitlines())<500,f'{name}: entrypoint length')
        require((root/'LICENSE').is_file() and (root/'NOTICE.md').is_file(),f'{name}: attribution')
        agents=sorted((root/'agents').glob('*.md'))
        require(len(agents)==roles,f'{name}: {roles} agents')
        for p in agents:
            require(f'(agents/{p.name})' in text,f'{name}: unrouted {p.name}')
            s=p.read_text()
            for h in ('## Role definition','## Input','## Procedure','## Output and handoff','## Quality gate and failure path'):
                require(h in s,f'{p.name}: {h}')
        for p in root.rglob('*.md'):
            for target in re.findall(r'\]\(([^ )]+)\)',p.read_text()):
                if target.startswith(('https://','http://','#','mailto:')):continue
                q=(p.parent/target.split('#')[0]).resolve()
                require(q.is_relative_to(root.resolve()) and q.exists(),f'{p}: {target}')
        data=package(root);require(data==package(root),f'{name}: reproducibility')
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            require(z.testzip() is None,f'{name}: ZIP CRC')
            actual={f.filename for f in z.infolist()}
            expected={f'{name}/{p.relative_to(root).as_posix()}' for p in root.rglob('*') if p.is_file()}
            require(actual==expected,f'{name}: archive membership')
            for path in actual:require(z.read(path)==(ROOT/path).read_bytes(),f'{name}: archive payload {path}')
        (ROOT/f'{name}.zip').write_bytes(data)
        report[name]={'version':VERSIONS[name],'roles':roles,'files':len(actual),'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()}
    # Contract checks: routes and major safeguards are present, NOT behavioural assertions.
    writer=(ROOT/'academic-paper/SKILL.md').read_text()
    research=(ROOT/'design-oriented-deep-research/SKILL.md').read_text()
    reviewer=(ROOT/'academic-paper-reviewer/SKILL.md').read_text()
    pipeline=(ROOT/'academic-pipeline/SKILL.md').read_text()
    for s, terms in [(writer,['P0 → P4 → scoped P7','NOT a discovery search','P1 SCIENTIFIC INVESTIGATION','P6 CRITICAL REVISION','P7 AUTHORIAL REFINEMENT','9 original modes']),
                     (research,['literature-informed scoping','DEEP READING','Devil’s Advocate checkpoint 1','Devil’s Advocate checkpoint 2','Devil’s Advocate checkpoint 3','7 original modes']),
                     (reviewer,['re-review','5 original modes','not human peer review']),
                     (pipeline,['2.5','4.5','10 original identifiers','optional','manual handoff'])]:
        for t in terms:require(t in s,f'missing route: {t}')
    # Verify tables as actual ordered contracts, not only isolated tokens.
    phase_rows=re.findall(r'^\| (P[0-7]) [A-Z][^|]*\|',writer,re.M)
    require(phase_rows==[f'P{i}' for i in range(8)],f'Academic Paper ordered phases: {phase_rows}')
    loop_rows=re.findall(r'^\| ([ABC]) — [^|]*\|',writer,re.M)
    require(loop_rows==['A','B','C'],f'Academic Paper loops: {loop_rows}')
    gate_rows=re.findall(r'^\| (G[1-5]) [^|]*\|',writer,re.M)
    require(gate_rows==[f'G{i}' for i in range(1,6)],f'Academic Paper gates: {gate_rows}')
    mode_section=writer.split('## Operational modes (9 original modes)',1)[1].split('### Editorial intervention depth',1)[0]
    mode_rows=re.findall(r'^\| (full|outline-only|revision|abstract-only|lit-review|format-convert|citation-check|plan|revision-coach) \|',mode_section,re.M)
    require(mode_rows==['full','outline-only','revision','abstract-only','lit-review','format-convert','citation-check','plan','revision-coach'],f'Academic Paper modes: {mode_rows}')
    for term in ('Agent call and verification contract','Defect routing: choose the smallest effective repair',
                 'LIMITED/BLOCKED','A skipped out-of-scope gate is not a pass','Format-only conversion bypasses prose refinement',
                 'Format-only conversion does not','at most two further repair rounds','researcher approval'):
        # The format-only guard appears in lower case in the role file.
        require(term.lower() in (writer+(ROOT/'academic-paper/agents/formatter_agent.md').read_text()).lower(),f'Academic Paper guard: {term}')
    for role, expected in {
        'intake_agent':('planned role calls','first missing dependency'),
        'argument_builder_agent':('An outline is optional','Loop A','Loop B','G2'),
        'structure_architect_agent':('Argument Plan','G2 sequence check','Loop B'),
        'literature_strategist_agent':('Loop A','G1','actual locator'),
        'draft_writer_agent':('G3 and G5','Loop B','Loop C','P7'),
        'citation_compliance_agent':('G4','source support','Peer Reviewer'),
        'peer_reviewer_agent':('original recorded criterion','P2','P6','issue ID'),
        'revision_coach_agent':('Loop C','responsible agents','Peer Reviewer'),
        'socratic_mentor_agent':('consequential unresolved decision','Argument Builder'),
        'abstract_bilingual_agent':('optional P5b','stable manuscript'),
        'formatter_agent':('Format-only conversion does not activate','G5'),
        'visualization_agent':('Loop C','figure-caption-text claim alignment'),
    }.items():
        body=(ROOT/'academic-paper/agents'/f'{role}.md').read_text()
        for term in expected: require(term in body,f'{role}: missing {term}')
    for f in ('authorial_voice_profile.md','writing_quality_check.md','scientific-prose-editor.md'):
        require((ROOT/'academic-paper/references'/f).read_bytes()==(ROOT/'design-oriented-deep-research/references'/f).read_bytes(),f'shared {f}')
    (ROOT/'manifest.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))
    print('PASS: role contracts, relative links, independent packaging, deterministic ZIPs, payload byte equality and static route checks.')
if __name__=='__main__':main()
