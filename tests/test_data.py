import json, re, unittest
from pathlib import Path
D = Path(__file__).resolve().parent.parent / 'data'
OPEN = {'MIT', 'Apache-2.0', 'BSD-2-Clause', 'BSD-3-Clause', 'ISC', 'CC0-1.0', 'CC-BY-4.0', 'Unlicense', '0BSD', 'MIT-0'}
load = lambda name: [json.loads(l) for l in open(D / name, encoding='utf-8') if l.strip()]

class Data(unittest.TestCase):
    def test_every_skill_has_its_facts_and_a_home_on_github(self):
        skills = load('skills.jsonl'); self.assertGreater(len(skills), 1000); prints = set()
        for s in skills:
            for k in ('repo', 'path', 'name', 'licence', 'stars', 'lines', 'files', 'has_scripts', 'print', 'look_at', 'link', 'places', 'subjects', 'words_shown'): self.assertIn(k, s)
            self.assertTrue(s['link'].startswith('https://github.com/' + s['repo'] + '/tree/'), s['link']); self.assertNotIn(s['print'], prints); prints.add(s['print'])
    def test_words_of_others_stand_only_under_an_open_licence(self):
        for s in load('skills.jsonl'):
            if s['description']: self.assertIn(s['licence'], OPEN, s['repo'])
            self.assertFalse(re.search(r'[<>`]', s['description']), s['link'])
            self.assertFalse(re.search(r'ignore (all |any )?(previous|prior|above) (instructions|rules)', s['description'], re.I), s['link'])
            self.assertFalse(re.search(r'https?://(?!github\.com/)|\bwww\.\w', s['description'], re.I), s['link'])      # no address of another site is passed on (2026-12-25)
    def test_the_repositories_add_up(self):
        repos, skills = load('repositories.jsonl'), load('skills.jsonl')
        self.assertEqual(sum(r['first_seen_here'] for r in repos), len(skills)); self.assertTrue(all(r['skills'] >= r['first_seen_here'] for r in repos))
    def test_the_programs_and_our_own_pages_carry_no_path_of_one_machine(self):
        top = D.parent      # the data and the subject pages hold other people's words and are not looked at here
        for p in list(top.glob('tools/*.py')) + list(top.glob('tools/*.sh')) + [top / 'README.md', top / 'NOTICE.md'] + list(top.glob('skills/*/SKILL.md')):
            self.assertNotIn('/home/', p.read_text(encoding='utf-8', errors='replace'), p.name)

if __name__ == '__main__': unittest.main()
