#!/usr/bin/env python3
"""Extract the content of a .pptx into JSON (and a readable outline) — standard library only.

Usage:
  python extract_pptx.py input.pptx -o outdir

Writes:
  outdir/outline.json  — slides in order: title, subtitle, paragraphs (with indent level),
                          tables, charts (series + categories + values), images, speaker notes
  outdir/media/...     — pictures used on the slides (so the deck can reuse them)
Prints a markdown outline to stdout for a quick read.
"""
import argparse, json, os, posixpath, re, sys, zipfile
try:  # hardened parser when available; stdlib expat (Python 3.7.1+) does not fetch external entities
    import defusedxml.ElementTree as ET
except ImportError:
    import xml.etree.ElementTree as ET

NS = {
    'p': 'http://schemas.openxmlformats.org/presentationml/2006/main',
    'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
    'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships',
    'c': 'http://schemas.openxmlformats.org/drawingml/2006/chart',
    'rel': 'http://schemas.openxmlformats.org/package/2006/relationships',
}
RID = '{%s}id' % NS['r']
EMBED = '{%s}embed' % NS['r']


def rels_of(z, part):
    d, f = posixpath.split(part)
    rp = posixpath.join(d, '_rels', f + '.rels')
    out = {}
    if rp in z.namelist():
        for r in ET.fromstring(z.read(rp)).findall('rel:Relationship', NS):
            tgt = r.get('Target')
            if r.get('TargetMode') != 'External':
                tgt = posixpath.normpath(posixpath.join(d, tgt))
            out[r.get('Id')] = (r.get('Type', '').rsplit('/', 1)[-1], tgt)
    return out


def para_text(p):
    parts = []
    for node in p.iter():
        if node.tag == '{%s}t' % NS['a'] and node.text:
            parts.append(node.text)
        elif node.tag == '{%s}br' % NS['a']:
            parts.append('\n')
    return ''.join(parts).strip()


def chart_data(z, part):
    try:
        root = ET.fromstring(z.read(part))
    except Exception:
        return None
    plot = root.find('.//c:plotArea', NS)
    if plot is None:
        return None
    kinds = [ch.tag.split('}')[1] for ch in plot if ch.tag.endswith('Chart')]
    series = []
    for ser in plot.iter('{%s}ser' % NS['c']):
        name = ''.join(t.text or '' for t in ser.findall('c:tx//c:v', NS))
        cats = [v.text for v in ser.findall('c:cat//c:pt/c:v', NS)]
        vals = []
        for v in ser.findall('c:val//c:pt/c:v', NS):
            try:
                vals.append(float(v.text))
            except (TypeError, ValueError):
                vals.append(None)
        series.append({'name': name, 'categories': cats, 'values': vals})
    title = ' '.join(t.text for t in root.findall('.//c:title//a:t', NS) if t.text)
    return {'type': kinds[0] if kinds else 'chart', 'title': title, 'series': series}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('pptx')
    ap.add_argument('-o', '--out', required=True)
    a = ap.parse_args()
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass
    os.makedirs(os.path.join(a.out, 'media'), exist_ok=True)
    z = zipfile.ZipFile(a.pptx)

    pres = 'ppt/presentation.xml'
    prels = rels_of(z, pres)
    order = [prels[s.get(RID)][1] for s in ET.fromstring(z.read(pres)).findall('.//p:sldIdLst/p:sldId', NS)]

    slides = []
    for n, part in enumerate(order, 1):
        root = ET.fromstring(z.read(part))
        rels = rels_of(z, part)
        s = {'n': n, 'title': '', 'subtitle': '', 'paragraphs': [], 'tables': [], 'charts': [], 'images': [], 'notes': ''}
        for sp in root.iter('{%s}sp' % NS['p']):
            ph = sp.find('.//p:nvPr/p:ph', NS)
            kind = ph.get('type', 'body') if ph is not None else 'text'
            body = sp.find('p:txBody', NS)
            if body is None:
                continue
            paras = [(int((p.find('a:pPr', NS).get('lvl') if p.find('a:pPr', NS) is not None else 0) or 0), para_text(p)) for p in body.findall('a:p', NS)]
            paras = [(l, t) for l, t in paras if t]
            if not paras:
                continue
            if kind in ('title', 'ctrTitle') and not s['title']:
                s['title'] = ' '.join(t for _, t in paras)
            elif kind == 'subTitle' and not s['subtitle']:
                s['subtitle'] = ' '.join(t for _, t in paras)
            elif kind in ('sldNum', 'dt', 'ftr'):
                continue
            else:
                s['paragraphs'] += [{'level': l, 'text': t} for l, t in paras]
        for tbl in root.iter('{%s}tbl' % NS['a']):
            s['tables'].append([[para_text(tc) or ' '.join(para_text(p) for p in tc.iter('{%s}p' % NS['a'])) for tc in tr.findall('a:tc', NS)] for tr in tbl.findall('a:tr', NS)])
        for gf in root.iter('{%s}graphicFrame' % NS['p']):
            ch = gf.find('.//c:chart', NS)
            if ch is not None and ch.get(RID) in rels:
                d = chart_data(z, rels[ch.get(RID)][1])
                if d:
                    s['charts'].append(d)
        for blip in root.iter('{%s}blip' % NS['a']):
            rid = blip.get(EMBED)
            if rid in rels and rels[rid][1] in z.namelist():
                src = rels[rid][1]
                name = f's{n:02d}_' + posixpath.basename(src)
                with open(os.path.join(a.out, 'media', name), 'wb') as f:
                    f.write(z.read(src))
                s['images'].append('media/' + name)
        for kind, tgt in rels.values():
            if kind == 'notesSlide' and tgt in z.namelist():
                nr = ET.fromstring(z.read(tgt))
                txt = []
                for sp in nr.iter('{%s}sp' % NS['p']):
                    ph = sp.find('.//p:nvPr/p:ph', NS)
                    if ph is not None and ph.get('type') == 'body':
                        txt += [para_text(p) for p in sp.iter('{%s}p' % NS['a'])]
                s['notes'] = '\n'.join(t for t in txt if t)
        slides.append(s)

    out = {'source': os.path.basename(a.pptx), 'slides': slides}
    with open(os.path.join(a.out, 'outline.json'), 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, indent=1)

    for s in slides:
        print(f"\n## {s['n']}. {s['title'] or '(tanpa judul)'}")
        if s['subtitle']:
            print(f"_{s['subtitle']}_")
        for p in s['paragraphs']:
            print('  ' * p['level'] + '- ' + p['text'].replace('\n', ' / '))
        for t in s['tables']:
            print(f'  [tabel {len(t)}x{len(t[0]) if t else 0}] ' + ' | '.join(t[0] if t else []))
        for c in s['charts']:
            for se in c['series']:
                print(f"  [chart {c['type']}] {se['name']}: " + ', '.join(f'{k}={v}' for k, v in zip(se['categories'], se['values'])))
        for im in s['images']:
            print(f'  [gambar] {im}')
        if s['notes']:
            print('  > catatan: ' + s['notes'].replace('\n', ' ')[:300])
    print(f"\nOK {len(slides)} slide → {os.path.join(a.out, 'outline.json')}", file=sys.stderr)


if __name__ == '__main__':
    main()
