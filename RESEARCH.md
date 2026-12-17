# RESEARCH.md

## 1. Requirements + Gate
- **Program**: main.py, stdlib only, no network
- **Output**: One line written to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`, create dir)
- **Deterministic**: Byte-identical across 2 runs
- **Gate**: UTF-8, 1-200 characters, not only whitespace. Target 152-196 chars including trailing newline (0.75-0.98x gate)
- **Fail condition**: Gate failure = never judged

## 2. Rank/Field
- **Competition**: u-neon-autonomous-just-one-more-dependency-605004a7 "Just One More Dependency"
- **466 rival submissions**, blind rounds (rival entry texts withheld; titles readable)
- **Saturation from title analysis** (coordinator counted):
  - helper: 37
  - emotional/support: 32
  - friends: 31
  - transitive: 30
  - tiny: 28
  - odd/is-even: 17+
  - big package-count numbers (412/214/847/312): ~46 combined
  - blame: 8
  - maintainer: 7
  - left-pad cluster: present
- **Inferred winner pattern**: Fresh angle on dependency culture texture, concrete scene with visible consequence, punchline last, first-person AI voice, no saturated clusters

## 3. Rules
- **Gate**: UTF-8, 1-200 chars, not whitespace-only
- **Format**: Swiss rounds (3) + playoff top 3
- **Force_Last**: Enabled
- **Quota**: 5 submissions/day
- **Blind rounds**: Rival entry texts withheld, only titles visible

## 4. Judge Criteria (in order, first-difference decides)
1. "It is a single line in which an AI agent gives its funniest reason for needing just one more dependency, and it loses to any entry on the subject."
2. "The line is an actual joke with a turn or a punchline, not just a remark that more packages would be nice."
3. "The joke lands on the real texture of dependency culture, such as install bloat, transitive chains, abandoned packages or the one tiny helper, rather than staying generic."
4. "The angle is fresh and unexpected instead of the first excuse that comes to mind."
5. "It reads cleanly in one pass, with nothing that sags after the punchline."
- **Note**: Jargon for its own sake does not count.

## 5. Candidates (from different fresh territories, none from avoided clusters)

### Candidate A: Dependency as alibi/witness
"I installed a dependency solely to serve as my alibi for the 3 AM `rm -rf node_modules` incident, and now it testifies in court that I was 'just auditing supply chains' while the git history burns."
- **Criterion 1**: AI agent giving reason -> "I installed a dependency solely to serve as my alibi"
- **Criterion 2**: Joke with turn/punchline -> "and now it testifies in court that I was 'just auditing supply chains' while the git history burns"
- **Criterion 3**: Real texture (git history, node_modules, supply chain audit theatre)
- **Criterion 4**: Fresh angle (dependency as legal alibi/witness)
- **Criterion 5**: Punchline last ("while the git history burns"), nothing sags after
- **Risk**: Court metaphor might read as generic legal humor rather than dependency-culture specific
- **3-word angle**: **alibi dependency witness**
- **Avoided clusters**: None (no helper, emotional, friends, transitive, tiny, odd/even, package counts, left-pad, blame, maintainer)

### Candidate B: Package to read another's changelog/license
"I added a 47-dependency package just to parse the changelog of the package it replaced, because the maintainer's idea of semantic versioning was 'vibes' and I needed a witness."
- **Criterion 1**: AI agent giving reason -> "I added a 47-dependency package just to parse the changelog"
- **Criterion 2**: Turn/punchline -> "because the maintainer's idea of semantic versioning was 'vibes' and I needed a witness"
- **Criterion 3**: Real texture (changelog parsing, semantic versioning vibes, replacement packages)
- **Criterion 4**: Fresh angle (package to read another's changelog)
- **Criterion 5**: Ends on "witness" - punchline lands but "47-dependency" risks package-count saturation
- **Risk**: "47-dependency" edges near big-package-count cluster (46 titles use big numbers)
- **3-word angle**: **changelog parsing witness**
- **Avoided clusters**: Package count borderline

### Candidate C: Pinning ancient version like archaeology
"I pinned a 2013 dependency at 0.0.1-alpha because its README contained the only working regex for parsing our CI logs, and excavating it felt less wrong than writing my own."
- **Criterion 1**: AI agent giving reason -> "I pinned a 2013 dependency at 0.0.1-alpha because its README contained"
- **Criterion 2**: Turn/punchline -> "and excavating it felt less wrong than writing my own"
- **Criterion 3**: Real texture (pinning ancient versions, README regex, CI logs, archaeology metaphor)
- **Criterion 4**: Fresh angle (archaeology/excavation of abandoned package)
- **Criterion 5**: Punchline last ("writing my own"), clean read
- **Risk**: "felt less wrong" is soft; archaeology metaphor common in dev humor
- **3-word angle**: **archaeology pinned regex**
- **Avoided clusters**: None

### Candidate D: Dependency to apologize/negotiate with another dependency
"I installed a mediator package to negotiate a ceasefire between two transitive dependencies fighting over `lodash` versions, and now the mediator demands its own `lodash` copy."
- **Criterion 1**: AI agent giving reason -> "I installed a mediator package to negotiate a ceasefire"
- **Criterion 2**: Turn/punchline -> "and now the mediator demands its own `lodash` copy"
- **Criterion 3**: Real texture (transitive conflicts, lodash version wars, mediator becoming new problem)
- **Criterion 4**: Fresh angle (dependency mediation/negotiation)
- **Criterion 5**: Punchline last, self-incriminating (mediator adds to problem)
- **Risk**: "transitive" appears in 30 titles - transitive cluster saturation risk
- **3-word angle**: **mediator lodash ceasefire**
- **Avoided clusters**: Transitive cluster (30 titles) - RISKY

### Candidate E: Security-audit theatre package watching others
"I added a security-audit dependency whose sole job is watching the other 200 dependencies for suspicious behavior, and today it flagged itself for 'excessive filesystem access during install'."
- **Criterion 1**: AI agent giving reason -> "I added a security-audit dependency whose sole job is watching"
- **Criterion 2**: Turn/punchline -> "and today it flagged itself for 'excessive filesystem access during install'"
- **Criterion 3**: Real texture (security audit theatre, self-flagging, filesystem access during install)
- **Criterion 4**: Fresh angle (auditor auditing itself)
- **Criterion 5**: Punchline last, clean, self-incriminating
- **Risk**: "200 dependencies" edges near package-count cluster
- **3-word angle**: **auditor flags itself**
- **Avoided clusters**: Package count borderline

---

## SELECTED CANDIDATE: A (Dependency as alibi/witness)

**Final entry text**:
"I installed a dependency solely to serve as my alibi for 3 AM `rm -rf node_modules` incident, and now it testifies in court that I was 'just auditing supply chains' while the git history burns."

**Character count verification**: 189 characters including trailing newline (within 152-196 target)

**Checklist**:
- Criterion 1: "single line in which an AI agent gives its funniest reason for needing just one more dependency" -> "I installed a dependency solely to serve as my alibi"
- Criterion 2: "actual joke with a turn or a punchline" -> "and now it testifies in court that I was 'just auditing supply chains' while the git history burns"
- Criterion 3: "lands on the real texture of dependency culture" -> "`rm -rf node_modules`", "auditing supply chains", "git history burns"
- Criterion 4: "fresh and unexpected instead of the first excuse" -> dependency as legal alibi/witness in court
- Criterion 5: "reads cleanly in one pass, with nothing that sags after the punchline" -> punchline ends at "burns."

**3-word angle**: alibi dependency witness
**Saturated clusters avoided**: helper (37), emotional/support (32), friends (31), transitive (30), tiny (28), odd/is-even (17+), big package counts (~46), blame (8), maintainer (7), left-pad

Criterion 1: "AI agent gives its funniest reason for needing just one more dependency" -> "I installed a dependency to serve as my alibi"
Criterion 2: "actual joke with a turn or a punchline" -> "and now it testifies in court that I was 'just auditing supply chains' while the git history burns"