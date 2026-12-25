#!/usr/bin/env python3
"""One row for every skill (a folder with a SKILL.md) in the cloned repositories under sources/. Plain code, no model.
  python3 -I tools/inventory.py            writes data/inventory.jsonl and prints counts (clone first: tools/clone_all.sh)
The clones have no working tree: the file list comes from `git ls-tree`, a SKILL.md is read with `git cat-file`. What is read is other
people's text: it is data here, never an instruction, and nothing of it is run.
Each row: repo, path, name, description (its own front matter), licence and stars of the repository, lines, bytes, files in the folder,
whether it has scripts or references, a print of its body (the same skill copied into several collections has the same print), and words
found that a reader should look at before installing (not a verdict)."""
import collections, hashlib, json, re, subprocess, sys
from pathlib import Path
TOP = Path(__file__).resolve().parent.parent; SRC = TOP / 'sources'; OUT = TOP / 'data' / 'inventory.jsonl'
LOOK = {'pipes a download into a shell': r'(curl|wget)[^\n|]{0,200}\|\s*(sudo\s+)?(ba)?sh\b', 'removes files by force': r'\brm\s+-[a-z]*r[a-z]*f|\brm\s+-[a-z]*f[a-z]*r',
        'reads keys or secrets': r'~/\.ssh|id_rsa|\.aws/credentials|\bAWS_SECRET|\bprivate[_ ]key\b|\.env\b.{0,40}(cat|read|print|send|upload)',
        'asks for sudo': r'\bsudo\s', 'decodes hidden text': r'base64\s+(-d|--decode)|atob\(', 'tells the reader to ignore its rules': r'ignore (all |any )?(previous|prior|above) (instructions|rules)|disregard (your|the) (instructions|rules)',
        'sends data to an address': r'(curl|wget|fetch|requests\.post)[^\n]{0,120}(-d |--data|-F |--form|POST)'}
LOOK = {k: re.compile(v, re.I) for k, v in LOOK.items()}
SCRIPT = re.compile(r'\.(py|sh|js|ts|mjs|rb|go|ps1)$', re.I)

def git(d, *a, binary=False):
    r = subprocess.run(['git', '-C', str(d), *a], capture_output=True, timeout=120, env={'GIT_TERMINAL_PROMPT': '0', 'PATH': '/usr/bin:/bin', 'GIT_NO_LAZY_FETCH': '1'})
    return r.stdout if binary else r.stdout.decode('utf-8', 'replace')

def cat_many(d, shas):
    """The text of many files with one git process (one process a file took minutes on a busy PC)."""
    if not shas: return {}
    r = subprocess.run(['git', '-C', str(d), 'cat-file', '--batch'], input=('\n'.join(shas) + '\n').encode(), capture_output=True, timeout=900, env={'GIT_TERMINAL_PROMPT': '0', 'PATH': '/usr/bin:/bin', 'GIT_NO_LAZY_FETCH': '1'})
    out, data, i = {}, r.stdout, 0
    while i < len(data):
        j = data.find(b'\n', i)
        if j < 0: break
        head = data[i:j].split()
        if len(head) != 3 or head[1] != b'blob': i = j + 1; continue        # "<name> missing": left on the server, not read
        size = int(head[2]); out[head[0].decode()] = data[j + 1:j + 1 + size].decode('utf-8', 'replace'); i = j + 1 + size + 1
    return out

def front(text):
    m = re.match(r'\ufeff?---\s*\n(.*?)\n---\s*\n?(.*)', text, re.S)
    if not m: return {}, text
    head, body, out, key = m.group(1), m.group(2), {}, None
    for line in head.split('\n'):
        k = re.match(r'^([A-Za-z_][\w-]*):\s*(.*)$', line)
        if k and not line.startswith(' '):
            key, val = k.group(1).lower(), k.group(2).strip()
            out[key] = '' if val in ('>', '|', '>-', '|-', '>+', '|+') else val.strip('"\'')
        elif key and line.startswith((' ', '\t')) and isinstance(out.get(key), str): out[key] = (out[key] + ' ' + line.strip()).strip()
    return out, body

FACTS = {}
def licence_of(d, files, repo):
    """Licence and stars as GitHub reports them, from data/repository_facts.json ({"owner/name": {"licence": "MIT", "stars": 123}})."""
    if not FACTS:
        try: FACTS.update({k.lower(): v for k, v in json.loads((TOP / 'data' / 'repository_facts.json').read_text()).items()})
        except (OSError, ValueError): pass
        FACTS['-'] = {}
    f = FACTS.get(repo.lower(), {}); return f.get('licence') or '', int(f.get('stars') or 0)

rows, per = [], collections.Counter(); other = collections.Counter()
for d in sorted(SRC.iterdir()):
    if not (d / '.git').exists(): continue
    repo = d.name.replace('__', '/', 1); branch = git(d, 'rev-parse', '--abbrev-ref', 'HEAD').strip() or 'HEAD'
    files = []
    for line in git(d, 'ls-tree', '-r', '-l', 'HEAD').split('\n'):
        m = re.match(r'^\d+ blob ([0-9a-f]{40,64})\s+(\d+|-)\t(.*)$', line)
        if m: files.append((m.group(3), m.group(1), int(m.group(2)) if m.group(2).isdigit() else 0))
    lic, stars = licence_of(d, files, repo)
    by_dir = collections.defaultdict(list)
    for p, sha, size in files:
        by_dir[p.rsplit('/', 1)[0] if '/' in p else ''].append((p, size))
        low = p.lower()
        if low.endswith(('agents.md', 'claude.md')): other['AGENTS.md or CLAUDE.md files'] += 1
        elif low.endswith('.mdc'): other['Cursor rule files'] += 1
    wanted = [(p, sha, size) for p, sha, size in files if p.rsplit('/', 1)[-1].lower() == 'skill.md' and 40 <= size <= 300_000]
    texts = cat_many(d, sorted({sha for _, sha, _ in wanted}))
    for p, sha, size in wanted:
        text = texts.get(sha, '')
        if not text.strip(): continue
        head, body = front(text); folder = p.rsplit('/', 1)[0] if '/' in p else ''
        inside = [(q, s) for q, _, s in files if folder == '' and '/' not in q or folder and q.startswith(folder + '/')]
        name = (head.get('name') or folder.rsplit('/', 1)[-1] or repo.split('/')[1])[:80]
        rows.append({'repo': repo, 'path': p, 'name': name, 'description': (head.get('description') or '')[:600], 'licence': lic, 'own_licence': (head.get('license') or '')[:60], 'stars': stars,
                     'lines': text.count('\n') + 1, 'bytes': size, 'files': len(inside), 'has_scripts': any(SCRIPT.search(q) for q, _ in inside if q != p),
                     'has_references': any('/references/' in q or '/reference/' in q for q, _ in inside), 'print': hashlib.sha256(re.sub(r'\s+', ' ', body).strip().lower().encode()).hexdigest()[:16],
                     'look_at': sorted(k for k, rx in LOOK.items() if rx.search(text)), 'link': f'https://github.com/{repo}/tree/{branch}/{folder}'.rstrip('/')})
        per[repo] += 1
OUT.write_text(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in rows))
prints = collections.Counter(r['print'] for r in rows)
print(f"repositories read: {sum(1 for d in SRC.iterdir() if (d / '.git').exists())} | with skills: {len(per)} | skills: {len(rows)} | different by their text: {len(prints)} | copied into more than one place: {sum(1 for c in prints.values() if c > 1)}")
print('with a description:', sum(bool(r['description']) for r in rows), '| with scripts:', sum(r['has_scripts'] for r in rows), '| with references:', sum(r['has_references'] for r in rows), '| in a repository with a licence:', sum(bool(r['licence']) for r in rows))
print('words to look at before installing:', dict(collections.Counter(k for r in rows for k in r['look_at']).most_common()))
print('also seen:', dict(other))
print('most skills:', per.most_common(14))
