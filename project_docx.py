"""
project_docx.py - the supporting information (SI) of one or more .khm projects as a Word document (.docx) that can be edited: for each
compound its name, structure, characterisation data and numbered figures and tables. Written directly (a .docx is a zip of XML files), so it
needs no other library. Each program has an identical copy, as of project.py.
"""
import base64
import datetime
import re
import struct
import zipfile
from html.parser import HTMLParser
from xml.sax.saxutils import escape

import project as pj

EMU = 914400                                                # per inch
WIDE = 6.1                                                  # inches between the margins
W = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"'
TITLES = {'LC': 'Chromatogram', 'HRMS': 'High-resolution mass spectrum', 'MS': 'Mass spectrum', 'IR': 'IR spectrum', 'UV-vis': 'UV-vis spectrum', 'Fluorescence': 'Fluorescence spectrum',
          'Synthesis': 'Synthesis', 'Purity': 'Purity', 'Calculation': 'Calculation', 'Other': 'Data'}


def clean(text):
    """Text that XML can hold."""
    return re.sub('[\x00-\x08\x0b\x0c\x0e-\x1f\ud800-\udfff\ufffe\uffff]', '', str(text))


class _Runs(HTMLParser):
    """The little HTML of project.py (sup, sub, i, br) as Word runs."""

    def __init__(self, bold=False):
        super().__init__(convert_charrefs=True); self.on, self.out, self.bold = [], [], bold

    def handle_starttag(self, tag, _a):
        self.out.append('<w:r><w:br/></w:r>') if tag == 'br' else self.on.append(tag)

    def handle_endtag(self, tag):
        if tag in self.on:
            self.on.remove(tag)

    def handle_data(self, t):
        p = ('<w:b/>' if self.bold else '') + ('<w:i/>' if 'i' in self.on else '') + ('<w:vertAlign w:val="superscript"/>' if 'sup' in self.on else '<w:vertAlign w:val="subscript"/>' if 'sub' in self.on else '')
        self.out.append(f"<w:r>{f'<w:rPr>{p}</w:rPr>' if p else ''}<w:t xml:space=\"preserve\">{escape(t)}</w:t></w:r>")


def runs(html, bold=False):
    r = _Runs(bold); r.feed(html); r.close(); return ''.join(r.out)


def para(body, style='', keep=False, before=''):
    p = (f'<w:pStyle w:val="{style}"/>' if style else '') + ('<w:keepNext/>' if keep else '') + before
    return f"<w:p>{f'<w:pPr>{p}</w:pPr>' if p else ''}{body}</w:p>"


def png_size(data):
    if data[:8] != b'\x89PNG\r\n\x1a\n' or len(data) < 24:
        raise ValueError('not a PNG picture')
    w, h = struct.unpack('>II', data[16:24])
    if not w or not h:
        raise ValueError('an empty picture')
    return w, h


def table(rows):
    n = max(len(r) for r in rows); out = ['<w:tbl><w:tblPr><w:tblStyle w:val="Grid"/><w:tblW w:w="0" w:type="auto"/></w:tblPr><w:tblGrid>' + f'<w:gridCol w:w="{int(WIDE * 1440 / n)}"/>' * n + '</w:tblGrid>']
    for i, r in enumerate(rows):
        head = '<w:trPr><w:cantSplit/><w:tblHeader/></w:trPr>' if i == 0 else '<w:trPr><w:cantSplit/></w:trPr>'
        out.append(f'<w:tr>{head}' + ''.join(f"<w:tc><w:tcPr><w:tcW w:w=\"0\" w:type=\"auto\"/></w:tcPr>{para(runs(pj.html.escape(clean(c)), bold=i == 0), 'Cell')}</w:tc>" for c in list(r) + [''] * (n - len(r))) + '</w:tr>')
    return ''.join(out) + '</w:tbl>'


def condition(line):
    """'500 MHz, DMSO-d6' of '1H NMR (500 MHz, DMSO-d6) δ ...'; 'ESI' of 'HRMS (ESI) m/z ...'; '' when the line has none."""
    m = re.match(r'[^()\n]{0,24}?\(((?:[^()]|\([^()]*\))*)\)', line.strip()); return m.group(1) if m else ''


class Document:
    def __init__(self, tr=lambda s: s):
        self.tr, self.body, self.media, self.figures, self.tables = tr, [], [], 0, 0

    def picture(self, png, width, name):
        """A centred picture, at most `width` inches wide and 7.5 high. False when it cannot be read."""
        try:
            data = base64.b64decode(png); w, h = png_size(data)
        except (ValueError, TypeError):
            return False
        k = min(width, 7.5 * w / h); cx, cy = int(k * EMU), int(k * h / w * EMU); self.media.append(data); n = len(self.media); alt = escape(clean(name), {'"': '&quot;'})
        self.body.append(para('<w:r><w:drawing><wp:inline xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" distT="0" distB="0" distL="0" distR="0">'
                              f'<wp:extent cx="{cx}" cy="{cy}"/><wp:docPr id="{n}" name="Picture {n}" descr="{alt}"/><a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">'
                              '<a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture"><pic:pic xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture">'
                              f'<pic:nvPicPr><pic:cNvPr id="{n}" name="image{n}.png"/><pic:cNvPicPr/></pic:nvPicPr><pic:blipFill><a:blip r:embed="img{n}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
                              f'<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing></w:r>',
                              keep=True, before='<w:jc w:val="center"/>'))
        return True

    def caption(self, kind, html):
        n = self.figures = self.figures + 1 if kind == 'Figure' else self.figures
        if kind == 'Table':
            n = self.tables = self.tables + 1
        self.body.append(para(runs(f'{self.tr(kind)} S{n}. ', bold=True) + runs(html), 'Caption', keep=kind == 'Table'))

    def title_of(self, r, name):
        k = r.get('kind') or 'Other'; c = condition(r.get('line', '')) if k.endswith('NMR') or k in ('HRMS', 'MS', 'IR') else ''
        t = self.tr('{k} spectrum').format(k=k) if k.endswith('NMR') else self.tr(TITLES.get(k, k)); return pj._line(clean(t + (f' ({c})' if c else ''))) + f" {self.tr('of')} {pj.html.escape(clean(name))}"

    def compound(self, p):
        d, s, tr = p.data, p.data['structure'], self.tr; name = clean(d['name'] or tr('Compound'))
        self.body.append(para(runs(pj.html.escape(name)), 'Heading1'))
        if s.get('png'):
            self.picture(s['png'], 2.6, name)
        if s.get('formula'):
            try:
                pj.parse_formula(s['formula']); m = dict(pj.masses(s['formula'])); f = pj._sub(s['formula'])
                self.body.append(para(runs(f"{tr('Formula')}: {f}. {tr('Molar mass')}: {m['Molar mass']}. {tr('Exact mass')}: {m['Exact mass']}.")))
            except ValueError:                              # typed by hand: as it is
                self.body.append(para(runs(f"{tr('Formula')}: {pj.html.escape(clean(s['formula']))}")))
        rs = p.ordered(); lines = [r for r in rs if r.get('line', '').strip()]
        for r in lines:
            t = pj._line(clean(r['line'].strip())); head = re.match(r'(?:<sup>\d+</sup>|[⁰¹²³⁴-⁹]+)?[A-Za-z][\w-]*(?: NMR)?(?= |:)', t) if r.get('kind') != 'Synthesis' else None
            self.body.append(para((runs(head.group(0), bold=True) + runs(t[head.end():])) if head else runs(t)))
        for r in rs:
            if r.get('program') == 'Kekulex' and r.get('kind') == 'Other' and s.get('png'):
                continue                                    # the drawing again: the structure stands at the top
            if r.get('png') and self.picture(r['png'], WIDE, f"{r.get('kind', '')} {name}"):
                self.caption('Figure', self.title_of(r, name) + '.')
            rows = [l.split('\t') for l in r.get('detail', '').strip().split('\n') if l.strip()]
            if len(rows) > 1 and max(map(len, rows)) > 1 and not r.get('line', '').strip():      # with a line, its values are in the text
                self.caption('Table', self.title_of(r, name) + f": {tr('values')}."); self.body.append(table(rows)); self.body.append(para(''))

    def save(self, path, title, language='en-US'):
        head = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'; ns = 'http://schemas.openxmlformats.org/'
        font = '<w:rFonts w:ascii="Calibri" w:hAnsi="Calibri" w:cs="Calibri" w:eastAsia="Calibri"/>'

        def style(i, name, ppr, rpr, base='Normal'):
            return f'<w:style w:type="paragraph" w:styleId="{i}"><w:name w:val="{name}"/>' + (f'<w:basedOn w:val="{base}"/>' if base else '') + f'<w:qFormat/><w:pPr>{ppr}</w:pPr><w:rPr>{rpr}</w:rPr></w:style>'
        styles = (f'<w:styles {W}><w:docDefaults><w:rPrDefault><w:rPr>{font}<w:sz w:val="22"/><w:lang w:val="{language}"/></w:rPr></w:rPrDefault></w:docDefaults>'
                  + '<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:qFormat/><w:pPr><w:spacing w:after="120" w:line="264" w:lineRule="auto"/></w:pPr></w:style>'
                  + style('Title', 'Title', '<w:spacing w:after="240"/>', '<w:b/><w:sz w:val="36"/>') + style('Heading1', 'heading 1', '<w:keepNext/><w:spacing w:before="240" w:after="120"/><w:outlineLvl w:val="0"/>', '<w:b/><w:sz w:val="28"/>')
                  + style('Caption', 'caption', '<w:spacing w:before="60" w:after="240"/>', '<w:sz w:val="20"/>') + style('Cell', 'Table text', '<w:spacing w:after="0" w:line="240" w:lineRule="auto"/>', '<w:sz w:val="18"/>')
                  + '<w:style w:type="table" w:default="1" w:styleId="TableNormal"><w:name w:val="Normal Table"/><w:tblPr><w:tblInd w:w="0" w:type="dxa"/><w:tblCellMar><w:left w:w="80" w:type="dxa"/><w:right w:w="80" w:type="dxa"/></w:tblCellMar></w:tblPr></w:style>'
                  + '<w:style w:type="table" w:styleId="Grid"><w:name w:val="Table Grid"/><w:basedOn w:val="TableNormal"/><w:tblPr><w:tblBorders>'
                  + ''.join(f'<w:{b} w:val="single" w:sz="4" w:space="0" w:color="999999"/>' for b in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV')) + '</w:tblBorders></w:tblPr></w:style></w:styles>')
        sect = '<w:sectPr><w:footerReference w:type="default" r:id="foot"/><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1417" w:right="1417" w:bottom="1417" w:left="1417" w:header="708" w:footer="708" w:gutter="0"/></w:sectPr>'
        foot = f'<w:ftr {W}>' + para('<w:r><w:t>S</w:t></w:r><w:fldSimple w:instr=" PAGE "><w:r><w:t>1</w:t></w:r></w:fldSimple>', before='<w:jc w:val="center"/>') + '</w:ftr>'
        t = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
        parts = {'[Content_Types].xml': f'<Types xmlns="{ns}package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/>'
                 '<Default Extension="png" ContentType="image/png"/>' + ''.join(f'<Override PartName="/{n}" ContentType="application/vnd.openxmlformats-{c}+xml"/>' for n, c in (
                     ('word/document.xml', 'officedocument.wordprocessingml.document.main'), ('word/styles.xml', 'officedocument.wordprocessingml.styles'), ('word/footer1.xml', 'officedocument.wordprocessingml.footer'),
                     ('docProps/core.xml', 'package.core-properties'))) + '</Types>',
                 '_rels/.rels': f'<Relationships xmlns="{ns}package/2006/relationships"><Relationship Id="doc" Type="{ns}officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>'
                 f'<Relationship Id="core" Type="{ns}package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/></Relationships>',
                 'docProps/core.xml': f'<cp:coreProperties xmlns:cp="{ns}package/2006/metadata/core-properties" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'
                 f'<dc:title>{escape(clean(title))}</dc:title><dcterms:created xsi:type="dcterms:W3CDTF">{t}</dcterms:created></cp:coreProperties>',
                 'word/_rels/document.xml.rels': f'<Relationships xmlns="{ns}package/2006/relationships"><Relationship Id="sty" Type="{ns}officeDocument/2006/relationships/styles" Target="styles.xml"/>'
                 f'<Relationship Id="foot" Type="{ns}officeDocument/2006/relationships/footer" Target="footer1.xml"/>'
                 + ''.join(f'<Relationship Id="img{i}" Type="{ns}officeDocument/2006/relationships/image" Target="media/image{i}.png"/>' for i in range(1, len(self.media) + 1)) + '</Relationships>',
                 'word/styles.xml': styles, 'word/footer1.xml': foot, 'word/document.xml': f'<w:document {W}><w:body>' + ''.join(self.body) + sect + '</w:body></w:document>'}
        with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as z:
            for n, x in parts.items():
                z.writestr(n, head + x)
            for i, data in enumerate(self.media, 1):
                z.writestr(f'word/media/image{i}.png', data, zipfile.ZIP_STORED)


def write(path, projects, tr=lambda s: s, language='en-US'):
    """The supporting information of the projects, in their order; figures and tables are numbered S1, S2 ... through the whole document."""
    d = Document(tr); title = tr('Supporting information'); d.body.append(para(runs(pj.html.escape(title)), 'Title'))
    for i, p in enumerate(projects):
        if i:
            d.body.append('<w:p><w:r><w:br w:type="page"/></w:r></w:p>')
        d.compound(p)
    d.save(path, title, language); return d.figures, d.tables
