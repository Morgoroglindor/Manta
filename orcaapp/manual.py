"""manual.py - the ORCA 7 manual as Markdown: full-text search ranked by hits, with a snippet per result, and the
keyword index built from its example inputs (data/keywords.json). No Qt here.

The manual is ORCA's own document, not part of this program: it is not installed with Manta and not kept in the
source folder, because it is not ours to pass on. Each person puts their own copy where they like and says where
that is - the ORCA manual folder in Settings, or the button on the manual tab - and Manuals beside the programs is
looked in as well, so one copy serves every checkout. folders() lists every place that is looked in, in order,
find() returns the first that really holds sections, and where_to_put_it() is what to tell someone who has none.
"""
import json
import os
import re
from dataclasses import dataclass

HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.dirname(HERE)                                 # the Manta folder (or the unpacked installed app)


def folders(setting=''):
    """Every place the manual may be, best first: the setting, Manuals beside the programs, then beside the program
    itself for anyone who would rather keep it there."""
    out = [os.path.join(setting, 'sections'), setting] if setting else []
    out.append(os.path.join(os.path.dirname(APP), 'Manuals', 'orca7-manual', 'sections'))
    out.append(os.path.join(APP, 'docs', 'orca7-manual', 'sections'))
    return [os.path.normpath(p) for p in out]


def where_to_put_it(setting=''):
    """What to tell someone whose copy of Manta has no manual: why it is not here, and where to put theirs."""
    return ("Manta does not come with ORCA's manual: it is ORCA's own document, so it is not ours to hand on with "
            'the program. Download it with your copy of ORCA (the ORCA forum publishes it), keep it as Markdown '
            'sections, and say where it is - the button below, or Settings, ORCA manual folder. Looked for it in:\n'
            + '\n'.join('    ' + p for p in folders(setting)))


def find(setting=''):
    """The first folder of folders() that really holds the manual, else '' (nothing was found)."""
    for p in folders(setting):
        if os.path.isdir(p) and any(fn.endswith('.md') for fn in os.listdir(p)):
            return p
    return ''


DEFAULT_DIR = find() or folders()[-1]


@dataclass
class Hit:
    file: str
    title: str
    score: float
    snippet: str
    count: int


class Manual:
    def __init__(self, folder=DEFAULT_DIR):
        self.folder = folder
        self.sections = {}                                  # file: (title, text)
        if os.path.isdir(folder):
            for fn in sorted(os.listdir(folder)):
                if fn.endswith('.md'):
                    text = open(os.path.join(folder, fn), encoding='utf-8', errors='replace').read()
                    first = text.splitlines()[0] if text else fn
                    self.sections[fn] = (re.sub(r'[#*]', '', first).strip(), text)
        try:
            self.keywords = json.load(open(os.path.join(HERE, 'data', 'keywords.json'), encoding='utf-8'))
        except (OSError, ValueError):
            self.keywords = {'simple': [], 'blocks': {}, 'where': {}}

    def available(self):
        return bool(self.sections)

    def titles(self):
        return [(fn, t) for fn, (t, _) in self.sections.items()]

    def text(self, fn):
        return self.sections.get(fn, ('', ''))[1].replace('\ufffd ', '').replace('\ufffd', '')

    def search(self, query, limit=40):
        """Sections holding every word of the query (an exact phrase scores higher, a title hit higher still)."""
        words = [w for w in re.split(r'\s+', query.strip()) if w]
        if not words:
            return []
        pats = [re.compile(re.escape(w), re.I) for w in words]
        phrase = re.compile(re.escape(query.strip()), re.I)
        hits = []
        for fn, (title, text) in self.sections.items():
            counts = [len(p.findall(text)) for p in pats]
            if not all(counts):
                continue
            n_phrase = len(phrase.findall(text)) if len(words) > 1 else counts[0]
            score = sum(min(c, 50) for c in counts) + 5 * n_phrase + 40 * sum(bool(p.search(title)) for p in pats)
            score /= (1 + len(text) / 200000)                # long chapters do not win only by length
            m = phrase.search(text) or pats[0].search(text)
            a = max(0, m.start() - 120)
            snip = re.sub(r'<!--.*?-->|<[^>]+>|[#*|`\ufffd]|[ℹ⚠]\s*(Note|Warning|Important)?|-{3,}|^\s*-\s',
                          ' ', text[a:m.end() + 160], flags=re.M)
            snip = re.sub(r'(?<![\w])_|_(?![\w])', '', snip)             # markdown _emphasis_ marks
            snip = re.sub(r'\s+', ' ', snip).strip()
            hits.append(Hit(fn, title, score, ('…' if a else '') + snip + '…', n_phrase))
        return sorted(hits, key=lambda h: -h.score)[:limit]

    def keyword_sections(self, word):
        """Sections whose example inputs use this keyword or %block."""
        w = word.strip()
        key = ('%' + w[1:].lower()) if w.startswith('%') else w.upper()
        return self.keywords.get('where', {}).get(key, [])

    def simple_keywords(self):
        return self.keywords.get('simple', [])

    def block_names(self):
        return sorted(self.keywords.get('blocks', {}))

    def block_keywords(self, block):
        seen, out = set(), []
        for k in self.keywords.get('blocks', {}).get(block.lower(), []):
            if k.lower() not in seen and re.fullmatch(r'[A-Za-z][A-Za-z0-9_\[\]]*', k) and not k.islower():
                seen.add(k.lower())
                out.append(k)
        return out
