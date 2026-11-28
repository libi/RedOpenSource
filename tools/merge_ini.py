#!/usr/bin/env python3
"""Merge RedOpenSource's INI overlays into your own copies of the game's INIs.

The overlays in ini-overlay/ hold only the keys this mod sets or changes, so they contain none of the game's own
text. Run this once, on INIs you extracted from your own copy of the game:

    python3 tools/merge_ini.py --retail <folder with your artmd.ini, snowmd.ini, ...> --out <output folder>

For each overlay [SECTION] the script sets every key in the section of the same name (replacing the key's line,
or adding it right under the header) and adds sections the INI does not have. Everything else is copied byte for
byte, line endings included. Only the Python standard library is needed.
"""
import argparse, os, re, sys

HDR = re.compile(r'^\s*\[([^\]\r\n]+)\]')
KEY = re.compile(r'^\s*([^=;\s][^=;]*?)\s*=')
HERE = os.path.dirname(os.path.abspath(__file__))
NAMES = ('artmd.ini', 'desertmd.ini', 'lunarmd.ini', 'snowmd.ini', 'temperatmd.ini', 'urbanmd.ini', 'urbannmd.ini')


def read_overlay(path):
    secs, order, cur = {}, [], None
    for raw in open(path, encoding='utf-8').read().splitlines():
        m = HDR.match(raw)
        if m:
            cur = m.group(1).strip()
            if cur not in secs: secs[cur] = []; order.append(cur)
        elif cur is not None and KEY.match(raw):
            secs[cur].append((KEY.match(raw).group(1).strip(), raw.strip()))
    return secs, order


def merge(text, overlay):
    secs, order = overlay
    eol = '\r\n' if '\r\n' in text else '\n'
    lines = text.split(eol)
    # first pass: the keys each overlay section's first occurrence already has
    have, cur, first = {}, None, set()
    for raw in lines:
        m = HDR.match(raw)
        if m:
            cur = m.group(1).strip()
            if cur in first: cur = None            # a repeated section header: leave that copy alone
            else: first.add(cur); have[cur] = set()
        elif cur is not None and KEY.match(raw):
            have[cur].add(KEY.match(raw).group(1).strip())
    want = {s: dict(secs[s]) for s in secs}
    out, cur, seen = [], None, set()
    for raw in lines:
        m = HDR.match(raw)
        if m:
            name = m.group(1).strip()
            cur = name if name not in seen else None
            seen.add(name)
            out.append(raw)
            if cur in want:                         # keys the section lacks go right under the header
                out += [v for k, v in secs[cur] if k not in have[cur]]
            continue
        k = KEY.match(raw)
        if cur in want and k and k.group(1).strip() in want[cur]:
            out.append(want[cur][k.group(1).strip()])   # the key exists: replace its line
            continue
        out.append(raw)
    extra = []
    for s in order:
        if s not in first: extra += [f'[{s}]'] + [v for _, v in secs[s]] + ['']
    return eol.join(extra + out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--retail', required=True, help='folder holding your own artmd.ini, snowmd.ini, ... (extracted from the game)')
    ap.add_argument('--out', required=True, help='output folder (created)')
    ap.add_argument('--overlay', default=os.path.join(HERE, '..', 'ini-overlay'))
    o = ap.parse_args()
    os.makedirs(o.out, exist_ok=True)
    for n in NAMES:
        src, ov = os.path.join(o.retail, n), os.path.join(o.overlay, n)
        if not os.path.exists(src): print(f'skip {n}: not in {o.retail}', file=sys.stderr); continue
        text = open(src, 'rb').read().decode('latin1')
        res = merge(text, read_overlay(ov))
        open(os.path.join(o.out, n), 'wb').write(res.encode('latin1', 'replace'))
        print(f'{n}: ok')


if __name__ == '__main__':
    main()
