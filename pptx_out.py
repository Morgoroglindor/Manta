"""
pptx_out.py - slides as a real .pptx: every title, caption and bullet stays text you can edit in PowerPoint, and the
figures go in as pictures. Written directly (a .pptx is a zip of XML files), so it needs no other library.

    Deck(title='', wide=True)       a new presentation (16:9, or 4:3 with wide=False)
    deck.title_slide(title, sub)    the opening slide
    deck.picture(title, png, text)  a figure with a title and, if you want, bullets beside or under it
    deck.bullets(title, lines)      a text slide
    deck.table(title, rows)         a table, as text in a grid of boxes
    deck.save(path)

What stays editable: every piece of text, because it is stored as text in the slide, not drawn into the picture. The
figure itself is a PNG - PowerPoint cannot edit a curve. Export the figure as an EMF from the program's own save
dialog if the curve itself has to be editable.
"""
import datetime
import struct
import zipfile
from xml.sax.saxutils import escape

EMU = 914400                                                # per inch
SIZES = {True: (13.333, 7.5), False: (10.0, 7.5)}           # 16:9 and 4:3, in inches
A = 'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"'
P = ('xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
     'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
     'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"')
CT = 'http://schemas.openxmlformats.org/package/2006/content-types'
REL = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
PKG = 'http://schemas.openxmlformats.org/package/2006/relationships'   # the namespace of a .rels file itself


def png_size(data):
    """(width, height) in pixels and the dots per inch of a PNG."""
    if data[:8] != b'\x89PNG\r\n\x1a\n':
        raise ValueError('Only PNG pictures can go into a presentation.')
    w, h = struct.unpack('>II', data[16:24])
    dpi = 96.0
    i = 8
    while i + 8 <= len(data):
        ln, kind = struct.unpack('>I4s', data[i:i + 8])
        if kind == b'pHYs' and i + 8 + 9 <= len(data):
            x, _y, unit = struct.unpack('>IIB', data[i + 8:i + 17])
            if unit == 1 and x:
                dpi = x * 0.0254
            break
        if kind == b'IDAT':
            break
        i += 12 + ln
    return w, h, dpi


def _runs(text, size, bold=False, colour=None, align=''):
    """One paragraph of text; keeps the line as text, which is the whole point."""
    col = f'<a:solidFill><a:srgbClr val="{colour}"/></a:solidFill>' if colour else ''
    pr = f'<a:pPr{" algn=\"" + align + "\"" if align else ""}/>' if align else ''
    return (f'<a:p>{pr}<a:r><a:rPr lang="en-US" sz="{int(size * 100)}" b="{1 if bold else 0}" dirty="0">{col}</a:rPr>'
            f'<a:t>{escape(str(text))}</a:t></a:r></a:p>')


def _box(ident, name, x, y, cx, cy, paragraphs, anchor='t', wrap=True):
    return (f'<p:sp><p:nvSpPr><p:cNvPr id="{ident}" name="{escape(name)}"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr>'
            f'<p:spPr><a:xfrm><a:off x="{int(x)}" y="{int(y)}"/><a:ext cx="{int(cx)}" cy="{int(cy)}"/></a:xfrm>'
            f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr>'
            f'<p:txBody><a:bodyPr wrap="{"square" if wrap else "none"}" anchor="{anchor}"><a:normAutofit/></a:bodyPr>'
            f'<a:lstStyle/>{"".join(paragraphs) or "<a:p/>"}</p:txBody></p:sp>')


def _pic(ident, name, rid, x, y, cx, cy):
    return (f'<p:pic><p:nvPicPr><p:cNvPr id="{ident}" name="{escape(name)}"/><p:cNvPicPr/><p:nvPr/></p:nvPicPr>'
            f'<p:blipFill><a:blip r:embed="rId{rid}"/><a:stretch><a:fillRect/></a:stretch></p:blipFill>'
            f'<p:spPr><a:xfrm><a:off x="{int(x)}" y="{int(y)}"/><a:ext cx="{int(cx)}" cy="{int(cy)}"/></a:xfrm>'
            f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr></p:pic>')


class Deck:
    def __init__(self, title='', wide=True, font='Calibri'):
        self.w_in, self.h_in = SIZES[bool(wide)]
        self.title = title; self.font = font
        self.slides = []                                     # [(xml body, [(name, bytes)])]

    # ---------------------------------------------------------------------------------------------- the slides
    def _slide(self, shapes, pictures=()):
        self.slides.append((''.join(shapes), list(pictures))); return len(self.slides)

    def title_slide(self, title, subtitle=''):
        W, H = self.w_in * EMU, self.h_in * EMU
        shapes = [_box(2, 'Title', 0.8 * EMU, H * 0.33, W - 1.6 * EMU, 1.3 * EMU,
                       [_runs(title, 40, True, align='ctr')], anchor='ctr')]
        if subtitle:
            shapes.append(_box(3, 'Subtitle', 0.8 * EMU, H * 0.33 + 1.4 * EMU, W - 1.6 * EMU, 1.0 * EMU,
                               [_runs(line, 18, align='ctr') for line in str(subtitle).splitlines()], anchor='t'))
        return self._slide(shapes)

    def bullets(self, title, lines, size=18):
        W, H = self.w_in * EMU, self.h_in * EMU
        shapes = [_box(2, 'Title', 0.6 * EMU, 0.35 * EMU, W - 1.2 * EMU, 0.9 * EMU, [_runs(title, 28, True)]),
                  _box(3, 'Body', 0.6 * EMU, 1.45 * EMU, W - 1.2 * EMU, H - 2.0 * EMU,
                       [_runs(x, size) for x in (lines if isinstance(lines, (list, tuple)) else str(lines).splitlines())])]
        return self._slide(shapes)

    def picture(self, title, png, text=(), caption='', beside=False):
        """A figure, with its title above it and bullets beside (beside=True) or a caption under it."""
        data = png if isinstance(png, bytes) else open(png, 'rb').read()
        w_px, h_px, dpi = png_size(data)
        W, H = self.w_in * EMU, self.h_in * EMU
        top = 1.35 * EMU
        room_w = (W * 0.58 if (beside and text) else W - 1.2 * EMU)
        room_h = H - top - (0.9 * EMU if caption else 0.4 * EMU)
        scale = min(room_w / (w_px / dpi * EMU), room_h / (h_px / dpi * EMU))
        cx, cy = w_px / dpi * EMU * scale, h_px / dpi * EMU * scale
        x = 0.6 * EMU if (beside and text) else (W - cx) / 2
        shapes = [_box(2, 'Title', 0.6 * EMU, 0.35 * EMU, W - 1.2 * EMU, 0.9 * EMU, [_runs(title, 28, True)]),
                  _pic(3, 'Figure', 1, x, top, cx, cy)]
        if text and beside:
            shapes.append(_box(4, 'Notes', x + cx + 0.3 * EMU, top, W - (x + cx + 0.9 * EMU), room_h,
                               [_runs(t, 16) for t in text]))
        elif text:
            shapes.append(_box(4, 'Notes', 0.6 * EMU, top + cy + 0.1 * EMU, W - 1.2 * EMU, 0.8 * EMU,
                               [_runs(t, 14) for t in text]))
        if caption:
            shapes.append(_box(5, 'Caption', 0.6 * EMU, H - 0.85 * EMU, W - 1.2 * EMU, 0.6 * EMU, [_runs(caption, 12)]))
        return self._slide(shapes, [('picture.png', data)])

    def table(self, title, rows, size=14):
        """A table as a grid of text boxes: every cell stays editable, and nothing depends on a table style."""
        W, H = self.w_in * EMU, self.h_in * EMU
        rows = [list(r) for r in rows if r is not None]
        if not rows:
            return self.bullets(title, ['(nothing to show)'])
        cols = max(len(r) for r in rows)
        x0, y0 = 0.6 * EMU, 1.45 * EMU
        cw = (W - 1.2 * EMU) / cols
        ch = min(0.45 * EMU, (H - y0 - 0.4 * EMU) / max(len(rows), 1))
        shapes = [_box(2, 'Title', 0.6 * EMU, 0.35 * EMU, W - 1.2 * EMU, 0.9 * EMU, [_runs(title, 28, True)])]
        ident = 3
        for i, r in enumerate(rows):
            for j in range(cols):
                cell = r[j] if j < len(r) else ''
                shapes.append(_box(ident, f'r{i}c{j}', x0 + j * cw, y0 + i * ch, cw, ch,
                                   [_runs(cell, size, bold=(i == 0))], wrap=True))
                ident += 1
        return self._slide(shapes)

    # ---------------------------------------------------------------------------------------------- writing it
    def _slide_xml(self, body):
        return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                f'<p:sld {P}><p:cSld><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'
                '<p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/>'
                f'<a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>{body}</p:spTree></p:cSld>'
                '<p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sld>')

    def save(self, path, author='Khemeia'):
        if not self.slides:
            self.title_slide(self.title or 'Presentation')
        W, H = int(self.w_in * EMU), int(self.h_in * EMU)
        n = len(self.slides)
        with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as z:
            types = ['<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>',
                     '<Default Extension="xml" ContentType="application/xml"/>',
                     '<Default Extension="png" ContentType="image/png"/>',
                     '<Override PartName="/ppt/presentation.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"/>',
                     '<Override PartName="/ppt/slideMasters/slideMaster1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideMaster+xml"/>',
                     '<Override PartName="/ppt/slideLayouts/slideLayout1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideLayout+xml"/>',
                     '<Override PartName="/ppt/theme/theme1.xml" ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/>',
                     '<Override PartName="/ppt/presProps.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presProps+xml"/>',
                     '<Override PartName="/ppt/viewProps.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.viewProps+xml"/>',
                     '<Override PartName="/ppt/tableStyles.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.tableStyles+xml"/>',
                     '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>',
                     '<Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>']
            types += [f'<Override PartName="/ppt/slides/slide{i + 1}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/>'
                      for i in range(n)]
            z.writestr('[Content_Types].xml', f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="{CT}">' + ''.join(types) + '</Types>')
            z.writestr('_rels/.rels', '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                       f'<Relationships xmlns="{PKG}">'
                       f'<Relationship Id="rId1" Type="{REL}/officeDocument" Target="ppt/presentation.xml"/>'
                       f'<Relationship Id="rId2" Type="{PKG}/metadata/core-properties" Target="docProps/core.xml"/>'
                       f'<Relationship Id="rId3" Type="{REL}/extended-properties" Target="docProps/app.xml"/></Relationships>')
            now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
            z.writestr('docProps/core.xml', '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                       '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
                       'xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" '
                       'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'
                       f'<dc:title>{escape(self.title or "Presentation")}</dc:title><dc:creator>{escape(author)}</dc:creator>'
                       f'<cp:lastModifiedBy>{escape(author)}</cp:lastModifiedBy>'
                       f'<dcterms:created xsi:type="dcterms:W3CDTF">{now}</dcterms:created>'
                       f'<dcterms:modified xsi:type="dcterms:W3CDTF">{now}</dcterms:modified></cp:coreProperties>')
            z.writestr('docProps/app.xml', '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                       '<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties" '
                       'xmlns:vt="http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes">'
                       f'<Application>{escape(author)}</Application><Slides>{n}</Slides></Properties>')
            sl = ''.join(f'<p:sldId id="{256 + i}" r:id="rId{i + 2}"/>' for i in range(n))
            z.writestr('ppt/presentation.xml', '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                       f'<p:presentation {P} saveSubsetFonts="1"><p:sldMasterIdLst><p:sldMasterId id="2147483648" r:id="rId1"/>'
                       f'</p:sldMasterIdLst><p:sldIdLst>{sl}</p:sldIdLst>'
                       f'<p:sldSz cx="{W}" cy="{H}"/><p:notesSz cx="{H}" cy="{W}"/></p:presentation>')
            rels = [f'<Relationship Id="rId1" Type="{REL}/slideMaster" Target="slideMasters/slideMaster1.xml"/>']
            rels += [f'<Relationship Id="rId{i + 2}" Type="{REL}/slide" Target="slides/slide{i + 1}.xml"/>' for i in range(n)]
            rels.append(f'<Relationship Id="rId{n + 2}" Type="{REL}/theme" Target="theme/theme1.xml"/>')
            rels.append(f'<Relationship Id="rId{n + 3}" Type="{REL}/presProps" Target="presProps.xml"/>')
            rels.append(f'<Relationship Id="rId{n + 4}" Type="{REL}/viewProps" Target="viewProps.xml"/>')
            rels.append(f'<Relationship Id="rId{n + 5}" Type="{REL}/tableStyles" Target="tableStyles.xml"/>')
            z.writestr('ppt/_rels/presentation.xml.rels', '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                       f'<Relationships xmlns="{PKG}">' + ''.join(rels) + '</Relationships>')
            z.writestr('ppt/theme/theme1.xml', _theme(self.font))
            z.writestr('ppt/presProps.xml', '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                       f'<p:presentationPr {P}/>')
            z.writestr('ppt/viewProps.xml', '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                       f'<p:viewPr {P}/>')
            z.writestr('ppt/tableStyles.xml', '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                       f'<a:tblStyleLst {A} def="{{5C22544A-7EE6-4342-B048-85BDC9FD1C3A}}"/>')
            z.writestr('ppt/slideMasters/slideMaster1.xml', _master())
            z.writestr('ppt/slideMasters/_rels/slideMaster1.xml.rels', '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                       f'<Relationships xmlns="{PKG}">'
                       f'<Relationship Id="rId1" Type="{REL}/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>'
                       f'<Relationship Id="rId2" Type="{REL}/theme" Target="../theme/theme1.xml"/></Relationships>')
            z.writestr('ppt/slideLayouts/slideLayout1.xml', _layout())
            z.writestr('ppt/slideLayouts/_rels/slideLayout1.xml.rels', '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                       f'<Relationships xmlns="{PKG}">'
                       f'<Relationship Id="rId1" Type="{REL}/slideMaster" Target="../slideMasters/slideMaster1.xml"/></Relationships>')
            for i, (body, pics) in enumerate(self.slides):
                z.writestr(f'ppt/slides/slide{i + 1}.xml', self._slide_xml(body))
                r = [f'<Relationship Id="rId{len(pics) + 1}" Type="{REL}/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>']
                for k, (name, data) in enumerate(pics):
                    media = f'image{i + 1}_{k + 1}.png'
                    z.writestr(f'ppt/media/{media}', data)
                    r.insert(k, f'<Relationship Id="rId{k + 1}" Type="{REL}/image" Target="../media/{media}"/>')
                z.writestr(f'ppt/slides/_rels/slide{i + 1}.xml.rels', '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                           f'<Relationships xmlns="{PKG}">' + ''.join(r) + '</Relationships>')
        return path


def _theme(font='Calibri'):
    cols = ('000000', 'FFFFFF', '44546A', 'E7E6E6', '0072B2', 'D55E00', '009E73', 'CC79A7', 'E69F00', '56B4E9')
    scheme = (f'<a:dk1><a:srgbClr val="{cols[0]}"/></a:dk1><a:lt1><a:srgbClr val="{cols[1]}"/></a:lt1>'
              f'<a:dk2><a:srgbClr val="{cols[2]}"/></a:dk2><a:lt2><a:srgbClr val="{cols[3]}"/></a:lt2>'
              + ''.join(f'<a:accent{i + 1}><a:srgbClr val="{c}"/></a:accent{i + 1}>' for i, c in enumerate(cols[4:10]))
              + '<a:hlink><a:srgbClr val="0563C1"/></a:hlink><a:folHlink><a:srgbClr val="954F72"/></a:folHlink>')
    fill = ('<a:fillStyleLst><a:solidFill><a:schemeClr val="phClr"/></a:solidFill>'
            '<a:solidFill><a:schemeClr val="phClr"/></a:solidFill>'
            '<a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:fillStyleLst>')
    line = ('<a:lnStyleLst>' + '<a:ln w="6350" cap="flat" cmpd="sng" algn="ctr"><a:solidFill><a:schemeClr val="phClr"/>'
            '</a:solidFill><a:prstDash val="solid"/></a:ln>' * 3 + '</a:lnStyleLst>')
    effect = '<a:effectStyleLst>' + '<a:effectStyle><a:effectLst/></a:effectStyle>' * 3 + '</a:effectStyleLst>'
    bg = ('<a:bgFillStyleLst><a:solidFill><a:schemeClr val="phClr"/></a:solidFill>'
          '<a:solidFill><a:schemeClr val="phClr"/></a:solidFill>'
          '<a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:bgFillStyleLst>')
    return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            f'<a:theme {A} name="Khemeia"><a:themeElements><a:clrScheme name="Khemeia">{scheme}</a:clrScheme>'
            f'<a:fontScheme name="Khemeia"><a:majorFont><a:latin typeface="{escape(font)}"/><a:ea typeface=""/>'
            f'<a:cs typeface=""/></a:majorFont><a:minorFont><a:latin typeface="{escape(font)}"/><a:ea typeface=""/>'
            f'<a:cs typeface=""/></a:minorFont></a:fontScheme>'
            f'<a:fmtScheme name="Khemeia">{fill}{line}{effect}{bg}</a:fmtScheme></a:themeElements>'
            '<a:objectDefaults/><a:extraClrSchemeLst/></a:theme>')


def _master():
    lvls = ''.join(
        f'<a:lvl{i}pPr marL="{(i - 1) * 342900}" algn="l" defTabSz="914400" rtl="0" eaLnBrk="1" latinLnBrk="0" hangingPunct="1">'
        f'<a:defRPr sz="1800" kern="1200"><a:solidFill><a:schemeClr val="tx1"/></a:solidFill>'
        f'<a:latin typeface="+mn-lt"/><a:ea typeface="+mn-ea"/><a:cs typeface="+mn-cs"/></a:defRPr></a:lvl{i}pPr>'
        for i in range(1, 10))
    styles = (f'<p:txStyles><p:titleStyle>{lvls}</p:titleStyle><p:bodyStyle>{lvls}</p:bodyStyle>'
              f'<p:otherStyle>{lvls}</p:otherStyle></p:txStyles>')
    return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            f'<p:sldMaster {P}><p:cSld><p:bg><p:bgRef idx="1001"><a:schemeClr val="bg1"/></p:bgRef></p:bg><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'
            '<p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/>'
            '</a:xfrm></p:grpSpPr></p:spTree></p:cSld>'
            '<p:clrMap bg1="lt1" tx1="dk1" bg2="lt2" tx2="dk2" accent1="accent1" accent2="accent2" accent3="accent3" '
            'accent4="accent4" accent5="accent5" accent6="accent6" hlink="hlink" folHlink="folHlink"/>'
            '<p:sldLayoutIdLst><p:sldLayoutId id="2147483649" r:id="rId1"/></p:sldLayoutIdLst>' + styles + '</p:sldMaster>')


def _layout():
    return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            f'<p:sldLayout {P} type="blank" preserve="1"><p:cSld name="Blank"><p:spTree>'
            '<p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'
            '<p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/>'
            '</a:xfrm></p:grpSpPr></p:spTree></p:cSld>'
            '<p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sldLayout>')
