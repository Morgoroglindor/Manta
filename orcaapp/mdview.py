"""mdview.py - turns the manual's converted Markdown (pymupdf4llm output) into clean HTML for a QTextBrowser.

The PDF conversion leaves: headings wrapped in ** **, ORCA example inputs flattened onto one line (sometimes as
headings), equations as garbled "picture text", note boxes as '### ℹ **Note**', and _emphasis_ with stray spaces.
Qt's own Markdown renderer underlines the emphasis and runs the inputs together, so this renders it itself. No Qt here.
"""
import html
import re

from . import theme

PICTURE = re.compile(r'<!-- Start of picture text -->(.*?)<!-- End of picture text -->', re.S)
CALLOUT = re.compile(r'^#{0,6}\s*(ℹ|⚠)?\s*\**\s*(Note|Notes|Important|Warning|Attention|Tip|Hint)\s*\**\s*:?\s*$', re.I)
INPUT_START = re.compile(r'^\s*(!\s*[A-Za-z]|%[A-Za-z]|\*\s*(xyz|int|gzmt|xyzfile)\b|\$new_job)', re.I)
BLOCK_SPLIT = re.compile(r'\s+(?=%[A-Za-z]|\*\s*(?:xyz|int|gzmt|xyzfile)\b|\bend\b|!\s*[A-Za-z]|\$new_job)', re.I)


def _inline(text):
    """Escapes, then turns the few Markdown marks the manual uses into HTML."""
    keep = {}

    def stash(m):
        keep[f'\x00{len(keep)}\x00'] = m.group(0)
        return f'\x00{len(keep) - 1}\x00'

    text = text.replace('�', '')
    text = re.sub(r'</?(sup|sub)>|<br>', stash, text)
    text = html.escape(text, quote=False)
    for k, v in keep.items():
        text = text.replace(html.escape(k, quote=False), v.replace('<br>', ' '))
    text = re.sub(r'`([^`]+)`', r'<code>\1</code>', text)
    text = re.sub(r'\*\*\s*([^*]+?)\s*\*\*', r'<b>\1</b>', text)
    text = re.sub(r'(?<![\w/])_([^_\n]+?)_(?![\w])', r'<i>\1</i>', text)
    text = re.sub(r'\s+([.,;:)])', r'\1', text)                  # "_basis set_ ." -> "basis set."
    text = re.sub(r'(https?://[^\s<]+)', r'<a href="\1">\1</a>', text)
    return text


def _input_block(text):
    """An example input flattened onto one line: put each block, 'end', '*' and '!' line on its own line."""
    text = re.sub(r'^#+\s*', '', text.replace('�', '').replace('**', ''))
    text = re.sub(r'_(#[^_]*)_', r'\1', text)                   # "_# a comment_"
    lines, depth = [], 0
    for part in BLOCK_SPLIT.split(text.strip()):
        part = part.strip()
        if not part:
            continue
        low = part.lower()
        if low.startswith('end'):
            depth = max(0, depth - 1)
            lines.append('  ' * depth + 'end')
            rest = part[3:].strip()
            if rest:
                lines.append('  ' * depth + rest)
            continue
        if part.startswith('%') and not re.match(r'%(maxcore|moinp|base|id|compound)\b', low):
            head, _, rest = part.partition(' ')               # %block: its settings go on the lines below it
            lines.append('  ' * depth + head)
            depth += 1
            if rest.strip():
                lines.append('  ' * depth + rest.strip())
            continue
        lines.append('  ' * depth + part)
    return '<pre>' + html.escape('\n'.join(lines)) + '</pre>'


def _equation(body):
    nums = re.findall(r'\((\d+\.\d+)\)', body)
    label = f'Equation{"s" if len(nums) > 1 else ""} {", ".join(nums)}' if nums else 'Figure or equation'
    return (f'<p class="eq">{label}: shown in the PDF manual (the text conversion cannot reproduce '
            'mathematical notation).</p>')


def _table(rows):
    cells = [[c.strip() for c in r.strip().strip('|').split('|')] for r in rows]
    cells = [r for r in cells if not all(re.fullmatch(r':?-{2,}:?', c) for c in r if c)]
    if not cells:
        return ''
    out = ['<table class="grid" cellspacing="0" cellpadding="6">']
    for k, r in enumerate(cells):
        tag = 'th' if k == 0 else 'td'
        out.append('<tr>' + ''.join(f'<{tag}>{_inline(c)}</{tag}>' for c in r) + '</tr>')
    return ''.join(out) + '</table>'


def _callout(kind, paragraphs):
    warn = kind.lower() in ('warning', 'important', 'attention')
    bg, edge = (theme.RED_BG, theme.RED) if warn else (theme.NAVY_SOFT, theme.NAVY_TEXT)
    body = ''.join(f'<p>{p}</p>' for p in paragraphs)
    return (f'<table width="100%" cellspacing="0" cellpadding="10" style="background:{bg}; margin: 8px 0;">'
            f'<tr><td width="3" style="background:{edge};"></td><td><b>{html.escape(kind.capitalize())}</b>{body}'
            '</td></tr></table>')


def to_html(md):
    md = PICTURE.sub(lambda m: '\n\n@@EQ@@' + m.group(1).replace('\n', ' ') + '\n\n', md)
    blocks = re.split(r'\n\s*\n', md)
    out, k = [], 0
    while k < len(blocks):
        b = blocks[k].strip('\n')
        k += 1
        s = b.strip()
        if not s:
            continue
        if s.startswith('@@EQ@@'):
            out.append(_equation(s[6:]))
            continue
        m = CALLOUT.match(s)
        if m:                                                   # a note box: the paragraphs up to the next heading
            paras = []
            while k < len(blocks) and len(paras) < 3:
                nxt = blocks[k].strip()
                if not nxt or nxt.startswith('#') or nxt.startswith('|') or nxt.startswith('@@EQ@@'):
                    break
                paras.append(_inline(nxt) if not INPUT_START.match(nxt) else _input_block(nxt))
                k += 1
                if len(paras) == 1 and not nxt.endswith(':'):
                    break
            out.append(_callout(m.group(2), paras))
            continue
        if s.startswith('#'):
            level = len(s) - len(s.lstrip('#'))
            title = s.lstrip('#').strip()
            if INPUT_START.match(title.replace('**', '')):     # an input line that became a heading
                out.append(_input_block(title))
                continue
            title = re.sub(r'^[ℹ⚠]\s*', '', title)
            h = min(max(level, 1), 4)
            out.append(f'<h{h}>{_inline(title.replace("**", ""))}</h{h}>')
            continue
        lines = s.split('\n')
        if all(l.strip().startswith('|') for l in lines):
            out.append(_table(lines))
            continue
        if INPUT_START.match(s) or re.match(r'^_#', s):
            out.append(_input_block(s))
            continue
        if re.match(r'^\s*[-•]\s', s):                          # a list (one block may hold several items)
            items = re.split(r'\n(?=\s*[-•]\s)', s)
            if not out or not out[-1].endswith('</ul>') or out[-1].startswith('<pre'):
                out.append('<ul></ul>')
            for it in items:
                indent = len(it) - len(it.lstrip())
                text = re.sub(r'^\s*[-•]\s+', '', it).replace('\n', ' ')
                cls = ' class="sub"' if indent >= 2 else ''
                out[-1] = out[-1][:-5] + f'<li{cls}>{_inline(text)}</li></ul>'
            continue
        out.append(f'<p>{_inline(s.replace(chr(10), " "))}</p>')
    return '\n'.join(out)


def stylesheet():
    return f"""
    body {{ font-family: '{theme.FAMILY}'; font-size: {theme.SIZE}pt; color: {theme.TEXT}; }}
    h1 {{ font-size: {theme.SIZE + 8}pt; font-weight: 600; margin: 4px 0 14px 0; }}
    h2 {{ font-size: {theme.SIZE + 4}pt; font-weight: 600; margin: 22px 0 8px 0; }}
    h3 {{ font-size: {theme.SIZE + 1.5}pt; font-weight: 600; margin: 18px 0 6px 0; }}
    h4 {{ font-size: {theme.SIZE}pt; font-weight: 600; margin: 14px 0 4px 0; color: {theme.MUTED}; }}
    p {{ margin: 0 0 10px 0; line-height: 145%; }}
    li {{ margin-bottom: 5px; line-height: 140%; }}
    li.sub {{ margin-left: 22px; }}
    pre {{ font-family: 'DejaVu Sans Mono', monospace; font-size: {theme.SIZE - 1}pt; background: {theme.CODE_BG}; color: {theme.NAVY_TEXT};
          padding: 10px; margin: 6px 0 12px 0; }}
    code {{ font-family: 'DejaVu Sans Mono', monospace; color: {theme.NAVY_TEXT}; }}
    table.grid {{ border: 1px solid {theme.LINE}; margin: 6px 0 14px 0; }}
    table.grid th {{ background: {theme.CODE_BG}; text-align: left; font-weight: 600; border-bottom: 1px solid {theme.LINE}; }}
    table.grid td {{ border-bottom: 1px solid {theme.LINE_SOFT}; }}
    p.eq {{ color: {theme.MUTED}; font-style: italic; font-size: {theme.SIZE - 1}pt; }}
    a {{ color: {theme.NAVY_TEXT}; }}
    """
