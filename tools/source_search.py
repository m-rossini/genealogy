#!/usr/bin/env python3
"""Replicable genealogy source search.

Parses a GEDCOM, builds prioritized search tasks for reputable sources,
merges findings recorded as JSON, scores each match with a confidence
percentage and writes one Markdown report (findings + the plan for the
next batch).

Run it again later to widen the search: the GEDCOM and the findings
directory are the only inputs, so updated sources or new findings simply
change the report.

Usage:
  python3 tools/source_search.py plan   [--limit N] [--out FILE]
  python3 tools/source_search.py report [--include-living] [--new-only]
  python3 tools/source_search.py status

Findings live in reports/findings/*.json, one object (or a list) per file:

  {
    "person": "@I61@",
    "source": "Geneanet",
    "url": "https://...",
    "title": "...",
    "snippet": "...",
    "searched_at": "2027-01-01",
    "record": {
      "name": "...", "birth": "1883", "place": "Attigliano",
      "relations": ["father: ...", "spouse: ..."]
    }
  }
"""
import argparse
import datetime as dt
import difflib
import json
import re
import unicodedata
import urllib.parse
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GEDCOM = ROOT / 'familia_marcos.ged'
FINDINGS = ROOT / 'reports' / 'findings'
REPORT = ROOT / 'reports' / 'source_search.md'
CACHE = ROOT / 'reports' / '.last_report.json'
PIVOT = '@I1@'
TODAY = dt.date.today()
# Someone with no death record is treated as living while this young.
LIVING_AGE = 110


# ---------------------------------------------------------------- GEDCOM

@dataclass
class Event:
    date: str = ''
    place: str = ''

    @property
    def year(self):
        m = re.search(r'\b(\d{4})\b', self.date)
        return int(m.group(1)) if m else None


@dataclass
class Person:
    id: str
    name: str = ''
    given: str = ''
    surname: str = ''
    married_name: str = ''
    sex: str = ''
    birth: Event = field(default_factory=Event)
    death: Event = field(default_factory=Event)
    parents: list = field(default_factory=list)
    spouses: list = field(default_factory=list)
    children: list = field(default_factory=list)
    sources: list = field(default_factory=list)

    @property
    def display(self):
        return ' '.join(x for x in (self.given, self.surname) if x) or self.name or self.id

    @property
    def living(self):
        if self.death.date:
            return False
        if self.birth.year and self.birth.year < TODAY.year - LIVING_AGE:
            return False
        return True

    @property
    def lifespan(self):
        b = self.birth.year or '?'
        d = self.death.year or ''
        return f'{b}-{d}' if d else f'b.{b}'

    def all_names(self):
        names = {self.display}
        for n in (self.surname, self.married_name):
            if n:
                names.add(n)
        return sorted(n for n in names if n)


def parse_gedcom(path):
    text = Path(path).read_text(encoding='utf-8-sig')
    records, cur = {}, None
    for line in text.splitlines():
        m = re.match(r'^(\d+)\s+(?:(@[^@]+@)\s+)?(\S+)(?:\s+(.*))?$', line)
        if not m:
            continue
        lvl, xref, tag, val = int(m.group(1)), m.group(2), m.group(3), (m.group(4) or '').strip()
        if lvl == 0:
            cur = {'xref': xref, 'tag': tag, 'lines': []}
            if xref:
                records[xref] = cur
        elif cur is not None:
            cur['lines'].append((lvl, tag, val))

    people, families = {}, {}
    for xref, rec in records.items():
        if rec['tag'] == 'INDI':
            p = Person(id=xref)
            ev = None
            for lvl, tag, val in rec['lines']:
                if lvl == 1:
                    ev = tag if tag in ('BIRT', 'CHR', 'DEAT', 'BURI') else None
                    if tag == 'NAME':
                        p.name = val.replace('/', '').strip()
                    elif tag == 'GIVN':
                        p.given = val
                    elif tag == 'SURN':
                        p.surname = val
                    elif tag == '_MARNM':
                        p.married_name = val
                    elif tag == 'SEX':
                        p.sex = val
                    elif tag == 'SOUR':
                        p.sources.append(val)
                elif lvl == 2 and ev:
                    if tag == 'DATE':
                        (p.birth if ev in ('BIRT', 'CHR') else p.death).date = val
                    elif tag == 'PLAC':
                        (p.birth if ev in ('BIRT', 'CHR') else p.death).place = val
            people[xref] = p
        elif rec['tag'] == 'FAM':
            members = {'HUSB': [], 'WIFE': [], 'CHIL': []}
            for lvl, tag, val in rec['lines']:
                if lvl == 1 and tag in members:
                    members[tag].append(val)
            families[xref] = members
            for child in members['CHIL']:
                if child in people:
                    people[child].parents += members['HUSB'] + members['WIFE']
            parents = members['HUSB'] + members['WIFE']
            for parent in parents:
                if parent in people:
                    people[parent].children += members['CHIL']
                    people[parent].spouses += [x for x in parents if x != parent]
    return people, families


# ---------------------------------------------------------------- sources

def q(value):
    return urllib.parse.quote(str(value))


def year_range(p, pad=1):
    if not p.birth.year:
        return ''
    return f'{p.birth.year - pad}-{p.birth.year + pad}'


def region(p):
    place = (p.birth.place or p.death.place or '').lower()
    for key, words in {
        'brazil': ('brasil', 'brazil', 'são paulo', 'sao paulo', 'rio de janeiro', 'minas'),
        'italy': ('italia', 'italy', 'itália'),
        'spain': ('españa', 'espana', 'spain', 'madrid'),
        'germany': ('preussen', 'prussia', 'deutschland', 'westfalen', 'bochum'),
    }.items():
        if any(w in place for w in words):
            return key
    return ''


def source_tasks(p):
    """Reputable source searches for one person, most specific first."""
    name = p.display
    given, surname = p.given, p.surname
    yr, place = year_range(p), p.birth.place or ''
    tasks = []

    def add(source, query, url=''):
        tasks.append({'source': source, 'query': query, 'url': url})

    if given and surname:
        add('FamilySearch',
            f'"{name}" {p.birth.year or ""} {place}'.strip(),
            'https://www.familysearch.org/search/record/results?' + urllib.parse.urlencode({
                k: v for k, v in {'q.givenName': given, 'q.surname': surname,
                                 'q.birthLikeDate.from': p.birth.year or '',
                                 'q.birthLikeDate.to': p.birth.year or '',
                                 'q.birthLikePlace': place}.items() if v}))
        add('Geneanet',
            f'{given} {surname} {yr}',
            'https://en.geneanet.org/fonds/individus/?' + urllib.parse.urlencode(
                {'name': given, 'surname': surname, 'go': '1'}))
        add('WikiTree', f'site:wikitree.com "{name}" {p.birth.year or ""}'.strip())
        add('Find a Grave', f'site:findagrave.com "{name}" {yr}',
            'https://www.findagrave.com/memorial/search?' + urllib.parse.urlencode(
                {'firstname': given, 'lastname': surname, 'birthyear': p.birth.year or ''}))
        add('MyHeritage', f'site:myheritage.com "{name}" {yr}')

    r = region(p)
    if r == 'brazil':
        add('Arquivo Nacional', f'site:gov.br "{name}" {yr}')
        add('FamilySearch Brasil', f'site:familysearch.org "{name}" Brasil {yr}')
    elif r == 'italy':
        add('Portale Antenati', f'site:antenati.cultura.gov.it "{surname}" {place} {yr}')
    elif r == 'spain':
        add('PARES', f'site:pares.mcu.es "{name}" {yr}')
    elif r == 'germany':
        add('GEDBAS / CompGen', f'site:genealogy.net "{name}" {yr}')

    add('Web', f'"{name}" {p.birth.year or ""} {place} genealogy'.strip())
    return tasks


def priority(people):
    """Pivot, then ancestors, their spouses, descendants, then everyone."""
    order, seen = [], set()

    def push(x):
        if x in people and x not in seen:
            seen.add(x)
            order.append(x)

    push(PIVOT)
    frontier, depth = [PIVOT], 0
    while frontier and depth < 8:
        nxt = []
        for x in frontier:
            for parent in people[x].parents:
                if parent not in seen:
                    push(parent)
                    nxt.append(parent)
        frontier, depth = nxt, depth + 1
    for x in list(order):
        for spouse in people[x].spouses:
            push(spouse)
    for x in list(order):
        for child in people[x].children:
            push(child)
    for x in sorted(people):
        push(x)
    return order


# ---------------------------------------------------------------- scoring

def norm(text):
    text = unicodedata.normalize('NFKD', str(text or ''))
    text = ''.join(c for c in text if not unicodedata.combining(c))
    return re.sub(r'[^a-z0-9 ]+', ' ', text.lower()).split()


def name_score(person, record_name):
    a, b = norm(person.display), norm(record_name)
    if not a or not b:
        return 0
    overlap = len(set(a) & set(b)) / max(len(set(a)), 1)
    ratio = difflib.SequenceMatcher(None, ' '.join(a), ' '.join(b)).ratio()
    return round(100 * max(overlap, ratio))


def date_score(person, record_date):
    m = re.search(r'\b(\d{4})\b', str(record_date or ''))
    if not m or not person.birth.year:
        return 0
    diff = abs(int(m.group(1)) - person.birth.year)
    return {0: 100, 1: 85, 2: 70}.get(diff, 40 if diff <= 5 else 10)


def place_score(person, record_place):
    a = set(norm(person.birth.place))
    b = set(norm(record_place))
    if not a or not b:
        return 0
    if a & b:
        return 100 if len(a & b) >= 2 else 80
    return 0


def relation_score(person, relations, people):
    known = set()
    for x in person.parents + person.spouses + person.children:
        known |= set(norm(people[x].display)) if x in people else set()
    if not relations:
        return 0
    hits = 0
    for rel in relations:
        tokens = set(norm(rel))
        if tokens & known:
            hits += 1
    return 100 if hits >= 2 else 70 if hits == 1 else 0


def confidence(person, finding, people):
    rec = finding.get('record') or {}
    parts = {
        'name': (name_score(person, rec.get('name', '')), 30),
        'date': (date_score(person, rec.get('birth', '')), 30),
        'place': (place_score(person, rec.get('place', '')), 15),
        'relations': (relation_score(person, rec.get('relations'), people), 25),
    }
    total = round(sum(score * weight for score, weight in parts.values()) / 100)
    band = 'confirmed' if total >= 85 else 'probable' if total >= 60 else 'possible' if total >= 35 else 'weak'
    detail = ', '.join(f'{k} {s}x{w}' for k, (s, w) in parts.items())
    return total, band, detail


# ---------------------------------------------------------------- output

def initials(p):
    return ' '.join(f'{t[0]}.' for t in (p.given or p.name).split() if t) + (f' {p.surname}' if p.surname else '')


def identity(p, include_living):
    if p.living and not include_living:
        return f'{initials(p)} [{p.id}] (living, details withheld)'
    where = p.birth.place or p.death.place
    return f'{p.display} [{p.id}] {p.lifespan}' + (f' - {where}' if where else '')


def load_findings():
    out = []
    if FINDINGS.is_dir():
        for path in sorted(FINDINGS.glob('*.json')):
            data = json.loads(path.read_text(encoding='utf-8'))
            out += data if isinstance(data, list) else [data]
    return out


def key(f):
    return f"{f.get('person')}|{f.get('source')}|{f.get('url') or f.get('title')}"


def cmd_plan(args):
    people, _ = parse_gedcom(args.gedcom)
    order = priority(people)
    lines = ['# Genealogy source search plan', '', f'Pivot: {PIVOT}, {len(order)} people.', '']
    n = 0
    for x in order:
        p = people[x]
        if p.living and not args.include_living:
            continue
        tasks = source_tasks(p)
        lines += [f'## {identity(p, args.include_living)}', '']
        for task in tasks:
            n += 1
            if args.limit and n > args.limit:
                break
            lines.append(f'- [ ] **{task["source"]}** - `{task["query"]}`' + (f' - {task["url"]}' if task['url'] else ''))
        lines.append('')
        if args.limit and n > args.limit:
            lines.append(f'_(stopped at {args.limit} tasks)_')
            break
    out = Path(args.out) if args.out else ROOT / 'reports' / 'source_search_plan.md'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text('\n'.join(lines), encoding='utf-8')
    print(f'{n} tasks -> {out}')


def cmd_report(args):
    people, _ = parse_gedcom(args.gedcom)
    findings = load_findings()
    previous = set(json.loads(CACHE.read_text())) if CACHE.is_file() else set()
    current = {key(f) for f in findings}

    scored = []
    for f in findings:
        p = people.get(f.get('person'))
        if not p:
            continue
        if p.living and not args.include_living:
            continue
        if args.new_only and key(f) in previous:
            continue
        conf, band, detail = confidence(p, f, people)
        scored.append((p, f, conf, band, detail))
    scored.sort(key=lambda s: (priority(people).index(s[0].id), -s[2]))

    by_person = {}
    for item in scored:
        by_person.setdefault(item[0].id, []).append(item)

    lines = [
        '# Genealogy source search report',
        '',
        f'Generated {TODAY.isoformat()} from `{Path(args.gedcom).name}`. '
        f'{len(findings)} findings, {len(by_person)} people with matches.',
        '',
        'Confidence combines name (30), date (30), place (15) and relations (25): '
        '85+ confirmed, 60-84 probable, 35-59 possible, below 35 weak.',
        '',
    ]
    if not args.include_living:
        lines += ['Living people are redacted in this report (the repo is public). '
                  'Use `--include-living` for a local full copy.', '']
    if by_person:
        lines += ['## Matches', '']
        for pid, items in by_person.items():
            p = items[0][0]
            lines += [f'### {identity(p, args.include_living)}', '']
            if p.sources:
                lines.append(f'Existing GEDCOM sources: {", ".join(p.sources)}')
                lines.append('')
            for _, f, conf, band, detail in items:
                rec = f.get('record') or {}
                lines.append(f'- **{conf}% ({band})** - {f.get("source", "?")} - {detail}')
                lines.append(f'  - {f.get("title") or f.get("url") or "match"}')
                if f.get('url'):
                    lines.append(f'  - {f["url"]}')
                if f.get('snippet'):
                    lines.append(f'  - _{f["snippet"][:200]}_')
                if rec:
                    lines.append(f'  - record: {json.dumps(rec, ensure_ascii=False)}')
                lines.append(f'  - searched {f.get("searched_at", "?")}')
                lines.append('')
    else:
        lines += ['## Matches', '', 'No matches recorded yet.', '']

    lines += ['## Next batch (search plan)', '']
    n = 0
    for x in priority(people):
        p = people[x]
        if p.living and not args.include_living:
            continue
        if x in by_person:
            continue
        lines += [f'### {identity(p, args.include_living)}', '']
        for task in source_tasks(p):
            n += 1
            lines.append(f'- [ ] **{task["source"]}** - `{task["query"]}`' + (f' - {task["url"]}' if task['url'] else ''))
        lines.append('')
        if n >= args.plan_tasks:
            break

    out = Path(args.out)
    if args.new_only and out == REPORT:
        out = out.with_name('source_search_new.md')
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text('\n'.join(lines), encoding='utf-8')
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    CACHE.write_text(json.dumps(sorted(current)), encoding='utf-8')
    print(f'{len(scored)} findings, {len(by_person)} people -> {out}')


def cmd_status(args):
    people, families = parse_gedcom(args.gedcom)
    findings = load_findings()
    living = sum(1 for p in people.values() if p.living)
    print(f'people: {len(people)} ({living} living/unknown, {len(people) - living} deceased)')
    print(f'families: {len(families)}')
    print(f'findings: {len(findings)} across {len({f.get("person") for f in findings})} people')
    print(f'sources planned for the pivot: ' + ', '.join(t['source'] for t in source_tasks(people[PIVOT])))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--gedcom', default=str(GEDCOM))
    sub = ap.add_subparsers(dest='cmd', required=True)

    plan = sub.add_parser('plan', help='write the prioritized search task list')
    plan.add_argument('--limit', type=int, default=0)
    plan.add_argument('--include-living', action='store_true')
    plan.add_argument('--out')
    plan.set_defaults(fn=cmd_plan)

    rep = sub.add_parser('report', help='score findings and write the Markdown report')
    rep.add_argument('--include-living', action='store_true')
    rep.add_argument('--new-only', action='store_true')
    rep.add_argument('--plan-tasks', type=int, default=40)
    rep.add_argument('--out', default=str(REPORT))
    rep.set_defaults(fn=cmd_report)

    st = sub.add_parser('status', help='one-line summary')
    st.set_defaults(fn=cmd_status)

    args = ap.parse_args()
    args.fn(args)


if __name__ == '__main__':
    main()
