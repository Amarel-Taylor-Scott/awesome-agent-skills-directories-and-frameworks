#!/usr/bin/env python3
"""Folds copies and sorts the skills of data/inventory.jsonl by subject. Plain rules, no model.
  python3 -I tools/classify.py          writes data/skills.jsonl (one row for each different skill) and data/repositories.jsonl, prints the table
The same text in several collections is one skill. Its home is the copy in the smallest collection (an author's own repository is small, a
collection of other people's skills is large); with equal size the one with more stars. A subject is given by words in the skill's own name
and description; a skill may have several, the first is the one with most such words."""
import collections, json, re, sys
from pathlib import Path
TOP = Path(__file__).resolve().parent.parent; D = TOP / 'data'
SUBJECTS = [  # (name, words). Order breaks ties.
    ('security', r'security|vulnerab|pentest|penetration test|exploit|\bctf\b|malware|forensic|threat|owasp|reverse engineer|red team|incident response|cve\b|安全|逆向'),
    ('video', r'video|film|movie|remotion|ffmpeg|youtube|tiktok|\breels?\b|shorts\b|subtitle|caption|\bclips?\b|screen ?record|剪辑|视频|短剧|分镜|漫剧'),
    ('motion and animation', r'animation|animate|\bmotion\b|gsap|lottie|keyframe|easing|transition|动画|动效'),
    ('3D and games', r'blender|three\.?js|\b3d\b|\bgame|unity\b|unreal|godot|shader|webgl|sprite|游戏'),
    ('audio and music', r'audio|music|voice|speech|\btts\b|podcast|sound|transcri|音频|音乐|配音'),
    ('images', r'image|photo|picture|illustration|\bicons?\b|\bsvg\b|midjourney|stable diffusion|comfyui|poster|图片|生图|海报'),
    ('design and interfaces', r'design|\bui\b|\bux\b|figma|tailwind|\bcss\b|typograph|layout|landing page|brand|logo|colou?r|accessib|设计|界面'),
    ('research and science', r'research|paper|academic|scientific|literature|citation|arxiv|biolog|chemi|physics|genom|clinical|hypothes|论文|科研|学术|文献'),
    ('data and analysis', r'data analy|analytics|pandas|spreadsheet|excel|\bcsv\b|dashboard|visuali[sz]|chart|statistic|bigquery|etl\b|数据'),
    ('trading and finance', r'trading|trader|stock|invest|crypto|portfolio|equity|financial|accounting|invoice|bookkeep|tax\b|财务|股票'),
    ('marketing and sales', r'marketing|\bseo\b|\bads?\b|advertis|campaign|growth|social media|linkedin|instagram|twitter|\bsales\b|lead gen|\bcrm\b|outreach|copywrit|newsletter|营销|小红书|公众号'),
    ('writing and documents', r'writing|\bwrite|blog|article|documentation|\bdocs?\b|markdown|\bpdf\b|docx|pptx|slides?\b|presentation|\bppt\b|resume|translate|proofread|文章|写作|翻译'),
    ('product and business', r'product manag|\bprd\b|roadmap|\bokrs?\b|startup|business|strategy|pricing|legal|contract|\bhr\b|recruit|customer support|project manag|founder|创业|商业'),
    ('cloud and operations', r'docker|kubernetes|\bk8s\b|terraform|\baws\b|\bgcp\b|azure|cloudflare|ci/cd|deploy|devops|linux|serverless|monitoring|observab|incident|运维'),
    ('AI and agents', r'\bllm|prompt|\bagents?\b|\brag\b|embedding|fine-?tun|\bmcp\b|model context|\bevals?\b|benchmark|context engineering|memory|subagent|skill creat|智能体|提示词'),
    ('code', r'code review|refactor|debug|\btests?\b|testing|\btdd\b|\bgit\b|pull request|typescript|javascript|python|\brust\b|golang|\bjava\b|swift|kotlin|react|vue\b|next\.?js|frontend|backend|\bapi\b|\bsql\b|database|编程|代码'),
    ('learning', r'learn|tutor|teach|course|lesson|exam|study|interview|career|教育|学习|面试'),
    ('office and automation', r'calendar|notion|obsidian|e-?mail|slack|meeting|\btasks?\b|todo|automation|workflow|\bn8n\b|zapier|browser|scrap|自动化'),
]
SUBJECTS = [(n, re.compile(w, re.I)) for n, w in SUBJECTS]
ORDER = re.compile(r'ignore (all |any )?(previous|prior|above) (instructions|rules)|disregard (your|the) (instructions|rules)|system prompt|you must (now|always)', re.I)
OPEN = {'MIT', 'Apache-2.0', 'BSD-2-Clause', 'BSD-3-Clause', 'ISC', 'CC0-1.0', 'CC-BY-4.0', 'Unlicense', '0BSD', 'MIT-0'}   # a line of their own words may be shown with its source
ADDRESS = re.compile(r'https?://(?!github\.com/)|\bwww\.\w', re.I)   # an address of another site inside a description: a directory that assistants read does not pass it on

def subjects_of(r):
    text = (r['name'].replace('-', ' ').replace('_', ' ') + ' . ' + r['description'])
    hits = [(len(rx.findall(text)), -i, n) for i, (n, rx) in enumerate(SUBJECTS)]
    return [n for c, _, n in sorted(hits, reverse=True) if c][:3] or ['other']

# Left out of this list altogether: adult content and gambling. Counted, so the page can say how many.
NOT_LISTED = re.compile(r'nsfw|porn|hentai|erotic|\bnude|\bsex(y|ual)?\b|adult content|onlyfans|casino|gambl|\bbetting\b|sportsbook', re.I)
everything = [json.loads(l) for l in open(D / 'inventory.jsonl')]
rows = [r for r in everything if not NOT_LISTED.search(r['repo'] + ' ' + r['name'] + ' ' + r['description'])]
(D / 'left_out.json').write_text(json.dumps({'skill_files': len(everything) - len(rows), 'repositories_wholly': len({r['repo'] for r in everything} - {r['repo'] for r in rows})}))
size = collections.Counter(r['repo'] for r in rows); by_print = collections.defaultdict(list)
for r in rows: by_print[r['print']].append(r)
skills = []
for pr, group in by_print.items():
    group.sort(key=lambda r: (size[r['repo']], -r['stars'], r['repo'], r['path']))
    home = dict(group[0]); others = []
    for g in group[1:]:
        if g['repo'] != home['repo'] and g['repo'] not in others: others.append(g['repo'])
    home['places'] = len({g['repo'] for g in group}); home['also_in'] = others[:6]; home['subjects'] = subjects_of(home)
    home['words_shown'] = home['licence'] in OPEN and not ORDER.search(home['description']) and not ADDRESS.search(home['description'])
    if not home['words_shown']: home['description'] = ''      # no open licence, words that speak to the reader, or an address of another site: the facts stay, the words are not repeated
    home['description'] = re.sub(r'[<>`]', '', home['description'])
    skills.append(home)
skills.sort(key=lambda r: (-r['stars'], r['repo'], r['path']))
(D / 'skills.jsonl').write_text(''.join(json.dumps(s, ensure_ascii=False) + '\n' for s in skills))
repos = collections.defaultdict(lambda: {'skills': 0, 'own': 0, 'with_scripts': 0, 'look_at': 0, 'subjects': collections.Counter()})
for r in rows: repos[r['repo']]['skills'] += 1; repos[r['repo']]['stars'] = r['stars']; repos[r['repo']]['licence'] = r['licence']
for s in skills:
    x = repos[s['repo']]; x['own'] += 1; x['with_scripts'] += bool(s['has_scripts']); x['look_at'] += bool(s['look_at']); x['subjects'][s['subjects'][0]] += 1
out = [{'repo': k, 'stars': v.get('stars', 0), 'licence': v.get('licence', ''), 'skills': v['skills'], 'first_seen_here': v['own'], 'with_scripts': v['with_scripts'], 'to_look_at': v['look_at'], 'subjects': [n for n, _ in v['subjects'].most_common(3)]} for k, v in repos.items()]
out.sort(key=lambda r: -r['stars']); (D / 'repositories.jsonl').write_text(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in out))
tab = collections.defaultdict(lambda: [0, set(), 0, 0, 0])
for s in skills:
    t = tab[s['subjects'][0]]; t[0] += 1; t[1].add(s['repo']); t[2] += bool(s['has_scripts']); t[3] += bool(s['words_shown']); t[4] += bool(s['look_at'])
print(f'skills as files: {len(rows)} | different skills: {len(skills)} | repositories: {len(out)} | in more than one place: {sum(s["places"] > 1 for s in skills)}')
print(f'{"subject":26} {"skills":>7} {"repos":>6} {"scripts":>8} {"open licence":>13} {"to look at":>11}')
for n, t in sorted(tab.items(), key=lambda x: -x[1][0]): print(f'{n:26} {t[0]:>7} {len(t[1]):>6} {t[2]:>8} {t[3]:>13} {t[4]:>11}')
