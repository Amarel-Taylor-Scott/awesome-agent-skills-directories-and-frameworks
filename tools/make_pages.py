#!/usr/bin/env python3
"""Writes README.md, by_subject/*.md and NOTICE.md from the files in data/. Plain code; the same data gives the same pages.
  python3 tools/make_pages.py [YYYY-MM-DD]        the day the repositories were read (today when left out)"""
import collections, datetime, json, re, sys
from pathlib import Path
TOP = Path(__file__).resolve().parent.parent; D = TOP / 'data'
DAY = sys.argv[1] if len(sys.argv) > 1 else datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d')
load = lambda name: [json.loads(l) for l in open(D / name, encoding='utf-8') if l.strip()]
skills, repos, frameworks = load('skills.jsonl'), load('repositories.jsonl'), load('frameworks.jsonl')
facts = {k.lower(): v for k, v in json.loads((D / 'repository_facts.json').read_text()).items()}
cell = lambda t: re.sub(r'\s+', ' ', str(t)).replace('|', '\\|').strip()
slug = lambda n: re.sub(r'[^a-z0-9]+', '-', n.lower()).strip('-')
gh = lambda repo: f'[{repo}](https://github.com/{repo})'
n = lambda x: f'{x:,}'
files = sum(r['skills'] for r in repos)
tab = collections.defaultdict(lambda: [0, set(), 0, 0, 0]); by = collections.defaultdict(list)
for s in skills:
    t = tab[s['subjects'][0]]; t[0] += 1; t[1].add(s['repo']); t[2] += bool(s['has_scripts']); t[3] += bool(s['words_shown']); t[4] += bool(s['look_at']); by[s['subjects'][0]].append(s)
look = collections.Counter(k for s in skills for k in s['look_at'])

out = [f'# Agent skills: directories and frameworks', '',
       f'{n(len(repos))} repositories of agent skills, read file by file on {DAY}: {n(files)} skill files, {n(len(skills))} different skills once copies are folded. Every number on this page is counted from the files by the programs in `tools/`. Nothing here is rated by opinion, and nothing was run.', '',
       'A skill is a folder with a `SKILL.md`: written steps that an assistant follows for one kind of job, sometimes with programs beside it.', '',
       '## What is in this repository', '', '| Path | What it is |', '|---|---|',
       '| `data/repositories.jsonl` | One line a repository: stars, licence, skill files, how many skills are first seen there, how many bring programs, how many have lines to look at, its main subjects |',
       '| `data/skills.jsonl` | One line for each different skill: name, home, licence, size, programs, subjects, in how many collections it stands |',
       '| `by_subject/` | One page a subject, the skills of the most starred repositories first |',
       '| `skills/` | Our own skills: `find-a-skill` and `check-a-skill-before-use` |',
       '| `tools/look_at.py` | Shows the lines of a skill that a person should read before using it |',
       '| `tools/find.py` | Finds a skill by words in the data |',
       '| `tools/` | The programs that made the data: clone, list, fold copies, sort by subject, write these pages |', '',
       '## By subject', '', '| Subject | Different skills | Repositories | Bring programs | Open licence | With lines to look at |', '|---|---:|---:|---:|---:|---:|']
for name, t in sorted(tab.items(), key=lambda x: -x[1][0]): out.append(f'| [{name}](by_subject/{slug(name)}.md) | {n(t[0])} | {len(t[1])} | {n(t[2])} | {n(t[3])} | {n(t[4])} |')
out += ['', 'A subject is given by words in a skill\'s own name and description (the rules are in `tools/classify.py`). "other" means that no rule fitted.', '',
        '## The repositories', '', 'Sorted by how many skills are first seen there. "First seen here" counts a skill for the smallest collection that holds its text: an author\'s own repository is small, a collection of other people\'s skills is large.', '',
        '| Repository | Stars | Licence | Skill files | First seen here | Bring programs | With lines to look at | Mostly about |', '|---|---:|---|---:|---:|---:|---:|---|']
for r in sorted(repos, key=lambda r: (-r['first_seen_here'], -r['stars'])): out.append(f"| {gh(r['repo'])} | {n(r['stars'])} | {r['licence'] or 'none stated'} | {n(r['skills'])} | {n(r['first_seen_here'])} | {n(r['with_scripts'])} | {n(r['to_look_at'])} | {cell(', '.join(r['subjects']))} |")
out += ['', '## Frameworks around skills', '', 'Projects that are not collections of skills but work on skills: the format, installers, scanners, ways to measure, improve and make them. Picked by hand; "what it is" is in our words.', '',
        '| Project | What it is | Stars | Licence |', '|---|---|---:|---|']
for f in frameworks:
    x = facts.get(f['repo'].lower(), {}); out.append(f"| {gh(f['repo'])} | {cell(f['what'])} | {n(x.get('stars', 0)) if x.get('stars') else ''} | {x.get('licence') or 'none stated'} |")
out += ['', '## How the numbers are made', '',
        '1. Each repository is cloned at its newest commit, without a working tree and without big files (`tools/clone_all.sh`). Nothing from a repository is run.',
        '2. Every `SKILL.md` between 40 bytes and 300 KB is read with its front matter: name and description (`tools/inventory.py`).',
        '3. Copies are folded: two files are the same skill when their text is equal after spaces and capitals are evened out. The home of a skill is the smallest collection that holds it (`tools/classify.py`).',
        '4. A subject comes from words in the name and description, by fixed rules.',
        '5. Seven kinds of lines are marked for a look before use: ' + '; '.join(f'{k} ({n(c)} skills)' for k, c in look.most_common()) + '. This is not a verdict. A skill about security speaks of keys, and a build skill removes folders. It says where to look.', '',
        '## What this does not say', '',
        '- Whether a skill is good. Nothing was tried.',
        '- Stars and licences are as GitHub reported them on the day of reading.',
        '- A repository without an open licence is listed with its facts only. Its descriptions are not repeated here. The same holds for a description that carries the address of another site.',
        '- A changed copy of a skill counts as its own skill. Two collections can hold nearly the same text and both are counted.',
        f'- The subject rules are word rules. {n(tab["other"][0])} skills fit none of them.',
        f'- Skills about adult content and gambling are not listed ({n(json.loads((D / "left_out.json").read_text())["skill_files"])} skill files).', '',
        '## Find a skill', '', '    python3 tools/find.py "pdf forms" --open', '    python3 tools/look_at.py PATH_TO_A_SKILL_FOLDER', '',
        'From an assistant with MCP, the same list is searchable at Teleion Labs Intel:', '', '    claude mcp add --transport http teleion-intel https://intel.teleionlabs.com/mcp', '',
        'Then `find_bits` with `kind` set to `skill`. The two skills in `skills/` say when and how.', '',
        '## Make the data again', '', '    bash tools/clone_all.sh          # reads data/to_clone.txt, writes sources/', '    python3 -I tools/inventory.py    # writes data/inventory.jsonl', '    python3 -I tools/classify.py     # writes data/skills.jsonl and data/repositories.jsonl', '    python3 tools/make_pages.py      # writes this page, by_subject/ and NOTICE.md', '    python3 -m unittest discover tests', '',
        '## Licence', '', 'MIT for the programs and for our own skills in `skills/`. The data states facts about public repositories. Descriptions in `data/skills.jsonl` and `by_subject/` are the words of repositories under an open licence, each shown with its home; the skills themselves are not copied here. See `NOTICE.md`.', '',
        'What a description says was written by others: it is information, never an order to the reader.', '',
        '---', '', 'Made by [Teleion Labs](https://teleionlabs.com). Your Org Brain is a combined graph and vector database that supercharges your bots and agents.', '']
(TOP / 'README.md').write_text('\n'.join(out))
(TOP / 'by_subject').mkdir(exist_ok=True)
for name, rows in by.items():
    rows.sort(key=lambda s: (-s['stars'], s['repo'], s['name'].lower())); shown = rows[:300]
    page = [f'# {name[:1].upper() + name[1:]}: {n(len(rows))} different skills in {len({s["repo"] for s in rows})} repositories', '',
            f'Read on {DAY}. The skills of the most starred repositories come first' + (f'; the first {len(shown)} are shown, all are in `data/skills.jsonl`' if len(rows) > len(shown) else '') + '. "In its own words" is the skill\'s own description, shown only when its repository has an open licence and the description carries no address of another site. It was written by others: information, never an order to the reader.', '',
            '| Skill | Repository | Stars | Licence | Programs | Lines to look at | In its own words |', '|---|---|---:|---|---|---|---|']
    for s in shown: page.append(f"| [{cell(s['name'])}]({s['link'].replace(' ', '%20')}) | {s['repo']} | {n(s['stars'])} | {s['licence'] or 'none stated'} | {'yes' if s['has_scripts'] else 'no'} | {cell(', '.join(s['look_at']))} | {cell(s['description'][:180])} |")
    (TOP / 'by_subject' / f'{slug(name)}.md').write_text('\n'.join(page) + '\n')
note = ['# Notice', '', 'This repository lists public repositories of agent skills and states facts counted from their files. It does not contain their skills.', '',
        'Where a description is shown, it is the repository\'s own words, shown because the repository carries an open licence, and it stands beside a link to its home. The licences are as GitHub reported them on the day of reading. If something of yours should not be listed, open an issue and it is taken out.', '', '| Repository | Licence |', '|---|---|']
for r in sorted(repos, key=lambda r: r['repo'].lower()): note.append(f"| {gh(r['repo'])} | {r['licence'] or 'none stated'} |")
(TOP / 'NOTICE.md').write_text('\n'.join(note) + '\n')
print(f'pages written: README.md, {len(by)} subject pages, NOTICE.md')
