"""Parse openfootball/england league text files (Premier League + second tier) into one CSV.

Usage: python parse_openfootball.py <path-to-openfootball-england> <out.csv>
Two line formats occur:  'Home v Away 2-1 (1-0)'  and  'Home 2-1 (1-0) Away'.
"""
import re, sys, os
from datetime import date
import pandas as pd

ROOT, OUT = sys.argv[1], sys.argv[2]
MON = {m: i + 1 for i, m in enumerate('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split())}
DATE_RE = re.compile(r'^\s*\[?(Mon|Tue|Wed|Thu|Fri|Sat|Sun)\.?\s+([A-Z][a-z]{2})[/ ](\d{1,2})(?:\s+(\d{4}))?\]?\s*$')
SCORE = r'(\d+)\s*-\s*(\d+)(?:\s*\((\d+)\s*-\s*(\d+)\))?'
FMT_V = re.compile(r'^\s*(?:\d{1,2}[.:]\d{2})?\s*(.+?)\s+v\s+(.+?)\s+' + SCORE + r'\s*$')
FMT_S = re.compile(r'^\s*(?:\d{1,2}[.:]\d{2})?\s*(.+?)\s+' + SCORE + r'\s+(.+?)\s*$')

rows = []
for season in sorted(os.listdir(ROOT)):
    m = re.fullmatch(r'(\d{4})-(\d{2})', season)
    if not m:
        continue
    y0 = int(m.group(1))
    for fname, div in (('1-premierleague.txt', 'E0'), ('2-championship.txt', 'E1'), ('2-division1.txt', 'E1')):
        p = os.path.join(ROOT, season, fname)
        if not os.path.exists(p):
            continue
        cur = None
        for line in open(p, encoding='utf-8'):
            line = line.rstrip('\n')
            if not line.strip() or line.lstrip().startswith(('#', '=', '▪', '»')):
                continue
            d = DATE_RE.match(line)
            if d:
                mon, day = MON[d.group(2)], int(d.group(3))
                yr = int(d.group(4)) if d.group(4) else (y0 if mon >= 7 else y0 + 1)
                cur = date(yr, mon, day)
                continue
            # a date can also prefix the match on the same line, e.g. 'Sat Aug 6  12:45  A  1-0  B'
            d2 = re.match(r'^\s*(Mon|Tue|Wed|Thu|Fri|Sat|Sun)\s+([A-Z][a-z]{2})[/ ](\d{1,2})(?:\s+(\d{4}))?\s{2,}(.*)$', line)
            if d2:
                mon, day = MON[d2.group(2)], int(d2.group(3))
                yr = int(d2.group(4)) if d2.group(4) else (y0 if mon >= 7 else y0 + 1)
                cur = date(yr, mon, day); line = d2.group(5)
            mm = FMT_V.match(line)
            if mm:
                h, a, hg, ag, hh, ha = mm.groups()
            else:
                mm = FMT_S.match(line)
                if not mm:
                    continue
                h, hg, ag, hh, ha, a = mm.groups()
            if cur is None or ' v ' in h or ' v ' in a:
                continue
            rows.append(dict(Div=div, Season=y0, Date=cur, HomeTeam=h.strip(), AwayTeam=a.strip(),
                             FTHG=int(hg), FTAG=int(ag),
                             HTHG=int(hh) if hh else None, HTAG=int(ha) if ha else None))
df = pd.DataFrame(rows)
df['FTR'] = (df.FTHG > df.FTAG).map({True: 'H', False: ''}) + (df.FTHG < df.FTAG).map({True: 'A', False: ''})
df.loc[df.FTR == '', 'FTR'] = 'D'
df.to_csv(OUT, index=False)
print(df.groupby(['Season', 'Div']).size().unstack().to_string())
