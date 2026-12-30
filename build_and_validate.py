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
VERSIONS={name: "3.1.0-rc.4" for name in EXPECTED}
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
        # Readability diagrams summarise, but do not replace, operational tables.
        blocks=re.findall(r'### Workflow at a glance\n\n.*?\n\n```text\n(.*?)\n```',text,re.S)
        require(len(blocks)==1,f'{name}: one workflow diagram')
        diagram=blocks[0]
        require(set(re.findall(r'\[([a-z_]+_agent)\]',diagram))=={p.stem for p in agents},
                f'{name}: diagram agent identities')
        expected_stages={
            'academic-paper':[f'P{i}' for i in range(8)],
            'design-oriented-deep-research':[f'P{i}' for i in range(1,7)],
            'academic-paper-reviewer':[f'P{i}' for i in range(3)],
            'academic-pipeline':["STAGE "+x for x in ("1","2","2.5","3","4","3'","4'","4.5","5","6")],
        }[name]
        stages=re.findall(r'^=== ([^:]+):',diagram,re.M)
        require(stages==expected_stages,f'{name}: diagram stage identifiers {stages}')
        if name=='academic-paper':
            require(re.findall(r'\*\* (G[1-5]):',diagram)==[f'G{i}' for i in range(1,6)],'paper diagram gates')
            require(re.findall(r'LOOP ([ABC]):',diagram)==['A','B','C'],'paper diagram loops')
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
    # Three independently installable packages must share exact intellectual/editing protocols.
    primary=('academic-paper','design-oriented-deep-research','academic-paper-reviewer')
    shared=('authorial_voice_profile.md','reasoning.md','reading.md','scientific-prose-editor.md','research-through-design.md')
    for f in shared:
        reference=(ROOT/primary[0]/'references'/f).read_bytes()
        for other in primary[1:]:
            require(reference==(ROOT/other/'references'/f).read_bytes(),f'shared {f}: {other}')
    final_quality=(ROOT/primary[0]/'references'/'writing_quality_check.md').read_bytes()
    require(final_quality==(ROOT/primary[1]/'references'/'writing_quality_check.md').read_bytes(),'shared final check')
    profile=(ROOT/primary[0]/'references'/'authorial_voice_profile.md').read_text()
    for heading in ('Intellectual identity','Authorial voice','Argumentative architecture','Scientific authorship','Collaborative agency','Integrated Humanizer — final authorial refinement'):
        require(f'## {heading}' in profile,f'profile dimension: {heading}')
    require('not a second rewrite' in profile and 'no new or stronger claims' in profile.lower(),'profile: Humanizer fidelity')
    require('(authorial_voice_profile.md)' in final_quality.decode(),'P7 refers to same profile')
    # Table rows from the new diagnostic repertoires; expected progressions are
    # intentionally selective rather than mandatory chains. These checks inspect
    # written contracts; they are not evaluations of agent outputs.
    def rows(file,section,expected):
        body=file.read_text().split(section,1)[1]
        table=re.findall(r'^\| ([^|]+?) \|',body,re.M)
        require(table[:len(expected)+1][1:]==expected,f'{file.name}: {table[:len(expected)+1]}')
    base=ROOT/primary[0]/'references'
    rows(base/'reasoning.md','## Select the operation that advances the question',
         ['Conceptual clarification','Mechanism analysis','Relational/system reasoning','Comparative reasoning','Critical reasoning','Abductive reasoning','Generative reasoning','Reflexive reasoning'])
    rows(base/'scientific-prose-editor.md','## Choose the intellectual function, then compose',
         ['Descriptive','Explanatory','Conceptual','Critical','Synthetic','Reflective design','Argumentative'])
    rows(base/'reading.md','## Reading depth is a task choice',
         ['Orientation / screening','Targeted evidential reading','Analytical deep reading','Whole-work reading'])
    rows(base/'research-through-design.md','## Trace learning through making',
         ['Theoretical ground','Design requirement','Conjecture','Materialisation','Observation','Interpretation','Knowledge contribution'])
    rows(ROOT/'academic-paper-reviewer/references/review.md','## Five dimensions of critical assessment',
         ['Scientific','Epistemological','Methodological','Argumentative','Editorial'])
    for skill, role, terms in [
        ('academic-paper','argument_builder_agent',('reasoning operations','intellectual difficulty','actual analysis','An outline is optional')),
        ('academic-paper','draft_writer_agent',('integrated authorial profile','intellectual functions','Humanizer diagnostic','fidelity')),
        ('academic-paper','literature_strategist_agent',('analytical deep reading','whole-work coverage','reader interpretation')),
        ('design-oriented-deep-research','bibliography_agent',('reading depth','full text access from full-work inspection','reader’s inference')),
        ('design-oriented-deep-research','source_verification_agent',('actual reading scope','source’s own position','targeted deep rereading')),
        ('design-oriented-deep-research','synthesis_agent',('reasoning operations','claim/evidence map','actual intellectual result')),
        ('design-oriented-deep-research','report_compiler_agent',('integrated authorial profile','Humanizer diagnostic')),
        ('academic-paper-reviewer','field_analyst_agent',('epistemological','critical dimension')),
        ('academic-paper-reviewer','domain_reviewer_agent',('deep reading','reasoning operations')),
        ('academic-paper-reviewer','editorial_synthesizer_agent',('primary critical dimension','responsible repair role')),
    ]:
        body=(ROOT/skill/'agents'/f'{role}.md').read_text()
        for term in terms: require(term in body,f'{skill}/{role}: missing {term}')
    (ROOT/'manifest.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))
    print('PASS: role contracts, shared profiles and intellectual protocols, diagnostic tables, relative links, independent packaging, deterministic ZIPs, payload byte equality and static route checks.')
if __name__=='__main__':main()
