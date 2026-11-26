#!/usr/bin/env python3
"""Build a single-file cinematic deck from a deck JSON.

Usage:
  python build_deck.py deck.json -o out.html [--recipes custom.js] [--engine path/to/engine.html]

- Injects the deck JSON into assets/engine.html (the <script id="deck"> block).
- Optionally injects custom recipe JS into the <script id="custom-recipes"> block.
- Validates the deck and prints warnings (unknown recipe/transition, too much text,
  missing notes, missing image files). Exit code 1 only on hard errors.
Standard library only.
"""
import argparse, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_ENGINE = os.path.join(HERE, '..', 'assets', 'engine.html')

RECIPES = {
    'cover': ['headline|title'], 'boring': [], 'statement': ['lines|text'], 'counter': ['items|value'], 'chart': ['points'],
    'timeline': ['events'], 'list': ['items'], 'scale': ['items'], 'quote': ['text'],
    'image': ['src'], 'particles': ['texts|text'], 'compare': ['left', 'right'], 'custom': ['html'],
    # pack 4 story scenes
    'tower': ['points'], 'anchor': [], 'loop': [], 'swarm': [], 'dominoes': [], 'calendar': [], 'lamp': ['lights'],
    'selectall': [], 'aim': [], 'divide': ['left', 'right'], 'curve': [],
}
POSTS = {'film', 'dream', 'crisp', 'noir', 'neon', 'dawn'}
POSTKEYS = {'preset', 'bloom', 'threshold', 'radius', 'halation', 'ca', 'tone', 'exposure', 'contrast', 'saturation', 'lift', 'gain', 'grain', 'vignette'}
STORY = ('tower', 'anchor', 'loop', 'swarm', 'dominoes', 'calendar', 'lamp', 'selectall', 'aim', 'curve', 'divide')
TRANSITIONS = {'cut', 'fade', 'wash', 'slam', 'tear', 'fold', 'flaps', 'portal-in', 'portal-out', 'daybreak', 'line',
               'shatter', 'burn', 'glitch', 'liquid', 'cube', 'warp',
               'doorway', 'gridflip', 'melt', 'blocks', 'dots', 'clock', 'filmburn', 'ripple',
               'orbs', 'iris', 'blinds', 'swap', 'zoomblur', 'wind', 'split', 'hexagon', 'diagonal', 'tvoff', 'slide'}
BIG_TRANSITIONS = {'shatter', 'burn', 'glitch', 'warp', 'liquid', 'filmburn', 'melt', 'ripple', 'gridflip', 'doorway', 'wind', 'tvoff', 'zoomblur'}
TEXTFX = {'scramble', 'type', 'typewriter', 'glitch', 'marker', 'shine', 'flap', 'blur', 'neon', 'wave', 'gradient', 'reveal', 'outline', 'pop', 'underline', 'none'}
SCENEFX = {'grain', 'vignette', 'lightleak', 'tilt', 'marquee', 'marqueeTop', 'marqueeSpeed', 'burst', 'burstDelay', 'burstX', 'burstY',
           'letterbox', 'godrays', 'raysX', 'raysY', 'raysColor', 'flare', 'flareX', 'flareY', 'flareColor', 'weather', 'push', 'focus',
           'bubbles', 'network', 'networkCount', 'coderain', 'coderainChars', 'sparkles', 'rings', 'ringsX', 'ringsY', 'hud'}
WEATHER = {'rain', 'snow', 'embers'}
BGS = {'none', 'solid', 'aurora', 'stars', 'dust', 'grid', 'paper', 'mesh', 'dotgrid', 'waves'}
PALETTES = {'nocturne', 'paper', 'ultra', 'ember', 'forest', 'wine', 'mono', 'blank', 'cendekia', 'cendekia-deep', 'cendekia-light'}


def words(s):
    return len(re.sub(r'\*\*', '', str(s or '')).split())


def validate(deck, base_dir, custom_names):
    errs, warns = [], []
    scenes = deck.get('scenes')
    if not isinstance(scenes, list) or not scenes:
        errs.append('deck.scenes must be a non-empty list')
        return errs, warns
    ids = set()
    first = scenes[0].get('recipe', 'statement')
    if first == 'boring':
        warns.append('scene 1: the first scene must not be the white "boring" template — use recipe "cover"')
    elif first != 'cover':
        warns.append(f'scene 1: first scene is "{first}" — the deck should open with recipe "cover"')
    big = [s.get('enter') for s in scenes if s.get('enter') in BIG_TRANSITIONS]
    if len(big) > max(3, len(scenes) // 3):
        warns.append(f'{len(big)} "big" transitions ({", ".join(big)}) — keep them for turning points (about 1 in 3 scenes) or they stop feeling special')
    for a, b in zip(scenes, scenes[1:]):
        if a.get('enter') and a.get('enter') == b.get('enter') and a['enter'] in BIG_TRANSITIONS:
            warns.append(f'scenes {a.get("id")} → {b.get("id")}: same big transition "{a["enter"]}" twice in a row')
    arts = {'ridge', 'orbit', 'wave', 'bubbles', 'network', 'none'}
    for s in scenes:
        if s.get('recipe') == 'cover' and s.get('art') and s['art'] not in arts:
            warns.append(f'scene {s.get("id")}: unknown cover art "{s["art"]}" (use {sorted(arts)})')
    pal = (deck.get('theme') or {}).get('palette')
    if pal and pal not in PALETTES:
        warns.append(f'theme.palette "{pal}" unknown (use one of {sorted(PALETTES)})')
    for i, s in enumerate(scenes, 1):
        tag = f'scene {i} ({s.get("id", "?")})'
        sid = s.get('id')
        if not sid:
            warns.append(f'{tag}: no id (hash links and overview work better with ids)')
        elif sid in ids:
            errs.append(f'{tag}: duplicate id "{sid}"')
        elif re.search(r'-\d+$', sid):
            warns.append(f'{tag}: id ends in -number; #id-N links read N as the beat')
        ids.add(sid)
        r = s.get('recipe', 'statement')
        if r not in RECIPES and r not in custom_names:
            errs.append(f'{tag}: unknown recipe "{r}"')
        for req in RECIPES.get(r, []):
            if not any(k in s for k in req.split('|')):
                errs.append(f'{tag}: recipe "{r}" needs field {req.replace("|", " or ")}')
        e = s.get('enter')
        if e and e not in TRANSITIONS:
            warns.append(f'{tag}: unknown transition "{e}" (falls back to fade)')
        tfx = [s.get('textfx')] + [ln.get('fx') for ln in (s.get('lines') or []) if isinstance(ln, dict)]
        for t in tfx:
            if t and t not in TEXTFX:
                warns.append(f'{tag}: unknown textfx "{t}" (use {sorted(TEXTFX)})')
        fx = s.get('fx') or {}
        for k in fx:
            if k not in SCENEFX:
                warns.append(f'{tag}: unknown fx key "{k}" (use {sorted(SCENEFX)})')
        if fx.get('weather') and fx['weather'] not in WEATHER:
            warns.append(f'{tag}: fx.weather "{fx["weather"]}" unknown (use {sorted(WEATHER)})')
        overlays = [k for k in ('lightleak', 'godrays', 'flare', 'weather', 'bubbles', 'network', 'coderain', 'sparkles', 'rings') if fx.get(k)]
        if len(overlays) > 2:
            warns.append(f'{tag}: {len(overlays)} light/weather overlays ({", ".join(overlays)}) — more than 2 muddies the picture')
        if s.get('image') is None and s.get('recipe') == 'cover' and s.get('logo') and not str(s['logo']).startswith(('http', 'data:')) and not os.path.exists(os.path.join(base_dir, s['logo'])):
            warns.append(f'{tag}: cover logo "{s["logo"]}" not found next to the deck JSON')
        if fx.get('letterbox') and s.get('recipe') in ('list', 'compare', 'chart', 'timeline'):
            warns.append(f'{tag}: letterbox bars cover the top/bottom 110px — headings or notes in "{s.get("recipe")}" may be hidden')
        pst = s.get('post')
        if isinstance(pst, str) and pst not in POSTS:
            warns.append(f'{tag}: unknown post preset "{pst}" (use {sorted(POSTS)})')
        elif isinstance(pst, dict):
            for k in pst:
                if k not in POSTKEYS:
                    warns.append(f'{tag}: unknown post key "{k}" (use {sorted(POSTKEYS)})')
            if pst.get('preset') and pst['preset'] not in POSTS:
                warns.append(f'{tag}: unknown post preset "{pst["preset"]}"')
        if r in STORY:
            for j, cp in enumerate(s.get('captions') or []):
                if cp and words(cp) > 18:
                    warns.append(f'{tag}: captions.{j} has {words(cp)} words — keep one short sentence per beat, put the rest in notes')
        if r == 'tower' and len(s.get('points') or []) < 3:
            warns.append(f'{tag}: tower needs at least 3 points to read as a trend')
        if r == 'divide' and s.get('sweep') is not None and not isinstance(s.get('sweep'), int):
            warns.append(f'{tag}: divide.sweep must be a beat number')
        b = s.get('bg')
        if b and b not in BGS:
            warns.append(f'{tag}: unknown bg "{b}"')
        if s.get('palette') and s['palette'] not in PALETTES:
            warns.append(f'{tag}: unknown palette "{s["palette"]}"')
        # on-screen text budget: one idea per beat
        for ln in s.get('lines', []) or []:
            t = ln if isinstance(ln, str) else ln.get('text', '')
            if words(t) > 16:
                warns.append(f'{tag}: line has {words(t)} words — split it or move detail to notes: "{t[:50]}…"')
        for it in s.get('items', []) or []:
            if isinstance(it, dict) and words(it.get('text', '')) > 22:
                warns.append(f'{tag}: item text has {words(it.get("text"))} words — shorten')
        if r == 'list' and len(s.get('items', [])) > 6:
            warns.append(f'{tag}: list has {len(s["items"])} items — more than 6 rarely fits; split the scene')
        if r == 'compare':
            for side in ('left', 'right'):
                if len((s.get(side) or {}).get('points', [])) > 5:
                    warns.append(f'{tag}: compare.{side} has more than 5 points — will likely overflow')
        if not s.get('notes'):
            warns.append(f'{tag}: no speaker notes (detail cut from the screen belongs there)')
        if r == 'image':
            src = s.get('src', '')
            if src and not re.match(r'^(https?:|data:)', src) and not os.path.exists(os.path.join(base_dir, src)):
                warns.append(f'{tag}: image "{src}" not found next to the deck JSON')
    return errs, warns


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('deck')
    ap.add_argument('-o', '--out', required=True)
    ap.add_argument('--recipes', help='JS file with Cinema.recipe(...) calls')
    ap.add_argument('--engine', default=DEFAULT_ENGINE)
    a = ap.parse_args()
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

    with open(a.deck, encoding='utf-8') as f:
        deck = json.load(f)
    with open(a.engine, encoding='utf-8') as f:
        html = f.read()
    custom_js = ''
    if a.recipes:
        with open(a.recipes, encoding='utf-8') as f:
            custom_js = f.read()
    custom_names = set(re.findall(r"Cinema\.recipe\(\s*['\"]([\w-]+)['\"]", custom_js))

    errs, warns = validate(deck, os.path.dirname(os.path.abspath(a.deck)), custom_names)
    for w in warns:
        print('WARN ', w)
    for e in errs:
        print('ERROR', e)
    if errs:
        sys.exit(1)

    payload = json.dumps(deck, ensure_ascii=False, indent=1).replace('</', '<\\/')
    html, n = re.subn(r'(<script id="deck" type="application/json">)(.*?)(</script>)',
                      lambda m: m.group(1) + '\n' + payload + '\n' + m.group(3), html, count=1, flags=re.S)
    if n != 1:
        sys.exit('ERROR engine.html has no <script id="deck"> block')
    if custom_js:
        safe = custom_js.replace('</script', '<\\/script')
        html = re.sub(r'(<script id="custom-recipes">)(.*?)(</script>)',
                      lambda m: m.group(1) + '\n' + safe + '\n' + m.group(3), html, count=1, flags=re.S)
    title = (deck.get('title') or 'Cinematic Deck').replace('<', '&lt;')
    html = re.sub(r'<title>.*?</title>', lambda m: f'<title>{title}</title>', html, count=1)
    lang = deck.get('lang', 'id')
    html = re.sub(r'<html lang="[^"]*">', f'<html lang="{lang}">', html, count=1)

    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with open(a.out, 'w', encoding='utf-8') as f:
        f.write(html)
    beats_hint = sum(1 for _ in deck['scenes'])
    print(f'OK   wrote {a.out} — {beats_hint} scenes, {len(warns)} warning(s)')


if __name__ == '__main__':
    main()
