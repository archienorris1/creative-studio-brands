# SPEED: the reply speed and lead score checklist (AB Systems, 10 Dec 2026).
# From "Test Short 3 v3 - Reply speed over leads": faster replies, then an analytics view of where enquiries
# come from and how good they are per channel, with Google Ads getting a score back to optimise on.
# Run: python3 page.py  -> writes index.html next to this file.
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
CS = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
sys.path.insert(0, os.path.join(CS, '.claude/skills/content-lead-magnet/kit'))
from shell import Brand, page, code, checklist, ICON as I

def sheetbox(id_, label):          # a readable preview of the sheet; Copy takes the tab-separated rows with the formulas
    return (f'<div class="code"><div class="bar"><span>{label}</span><button class="copy" data-copy="{id_}" data-label="Copy">Copy</button></div>'
            f'<div class="sheet" id="{id_}-v"></div><pre id="{id_}" class="vh"></pre></div>')

CSS = '<style>.vh{position:absolute!important;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:pre}.sheet{overflow-x:auto;border-radius:10px;background:var(--card)}.sheet table{border-collapse:collapse;width:100%;font:14px/1.35 "IBM Plex Mono",ui-monospace,monospace;color:var(--ink)}.sheet th,.sheet td{border:1px solid var(--line);padding:8px 9px;text-align:left;white-space:nowrap}.sheet th{background:var(--alt);font-weight:600}.sheet td.f{color:var(--acc);font-weight:600}</style>'

b = Brand(os.path.abspath(os.path.join(HERE, '..', '..')))

CHANNELS = ['Google Ads', 'Website form', 'Phone', 'Facebook / Instagram', 'WhatsApp', 'Google Business Profile', 'Referral', 'Email']
ON = ['Google Ads', 'Website form', 'Phone', 'Facebook / Instagram']
# Example numbers only, labelled on the page as an example.
EXAMPLE = {'Google Ads': (40, 6), 'Website form': (18, 5), 'Phone': (25, 9), 'Facebook / Instagram': (30, 2),
           'WhatsApp': (12, 4), 'Google Business Profile': (10, 4), 'Referral': (6, 4), 'Email': (8, 2)}

HERO = """<svg viewBox="0 0 420 300" role="img" aria-label="An enquiry from Google Ads arrives at 08:02, is replied to at 08:06, is scored 3 out of 3, and the score goes back to Google Ads" style="width:100%;height:auto;display:block">
<g font-family="IBM Plex Sans">
<rect x="14" y="14" width="250" height="150" rx="16" fill="var(--card)" stroke="var(--line)" stroke-width="2"/>
<text x="34" y="46" fill="var(--mute)" font-size="13">New enquiry</text>
<rect x="160" y="30" width="88" height="24" rx="12" fill="var(--soft)"/><text x="204" y="47" text-anchor="middle" fill="var(--acc)" font-size="12" font-weight="600">Google Ads</text>
<text x="34" y="76" fill="var(--ink)" font-size="16" font-weight="600">"Can you quote for a boiler?"</text>
<g font-family="IBM Plex Mono" font-size="13">
<text x="34" y="106" fill="var(--mute)">in      08:02</text>
<text x="34" y="128" fill="var(--mute)">replied 08:06</text>
</g>
<rect x="164" y="96" width="84" height="44" rx="12" fill="var(--accf)"/><text x="206" y="124" text-anchor="middle" fill="#fff" font-size="18" font-weight="700">4 min</text>
<rect x="290" y="44" width="116" height="92" rx="16" fill="var(--strip)"/>
<text x="348" y="76" text-anchor="middle" fill="var(--onstrip)" font-size="13">Lead score</text>
<text x="348" y="114" text-anchor="middle" fill="var(--onstrip)" font-size="30" font-weight="700">3<tspan font-size="16" fill="var(--mute)">/3</tspan></text>
<path d="M264 90 H284" stroke="var(--ink)" stroke-width="2.5" stroke-linecap="round"/><path d="M280 84 l6 6 -6 6" fill="none" stroke="var(--ink)" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M348 136 V214 H140 V178" fill="none" stroke="var(--accf)" stroke-width="2.5" stroke-dasharray="6 6" stroke-linecap="round"/><path d="M134 184 l6 -8 6 8" fill="none" stroke="var(--accf)" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="60" y="230" width="300" height="52" rx="26" fill="var(--soft)"/>
<text x="210" y="262" text-anchor="middle" fill="var(--ink)" font-size="15" font-weight="600">The score goes back to Google Ads</text>
</g></svg>"""

STEPS = [
 ('Week 1: set it up', [
  ('inbox', 'Send every enquiry to one place', 'Form, calls, WhatsApp, DMs, email. One sheet or one inbox, not five.'),
  ('sheet', 'Make your lead log', 'Use the sheet builder above. Paste it into a new Google Sheet.'),
  ('ask', 'Know where each one came from', 'Ask "How did you find us?" on the form and on the phone.'),
  ('numbers', 'Give ads their own phone number', 'A tracking number per ad channel shows which one rang.'),
  ('alert', 'Turn on alerts for enquiries only', 'So you see them in minutes, not at the end of the day.'),
 ]),
 ('Every enquiry', [
  ('log', 'Log the time it came in', None),
  ('reply', 'Reply, then log the time you replied', 'The sheet works out the minutes for you.'),
  ('score', 'Score it 1, 2 or 3 after the first chat', '3 good fit and ready. 2 good fit, not yet. 1 wrong fit.'),
  ('booked', 'Mark it Y when it books', None),
 ]),
 ('Every Friday', [
  ('look', 'Look at the channel summary', 'Minutes to reply, average score, booked. One line per channel.'),
  ('slow', 'Fix the slowest channel first', 'The one with the longest reply time.'),
  ('spend', 'Move spend towards the best score', 'Not towards the most enquiries.'),
 ]),
 ('If you run Google Ads', [
  ('gclid', 'Save the click ID on your form', 'A hidden field that keeps the GCLID from the ad click.'),
  ('upload', 'Upload booked leads back to Google Ads', 'Goals, Conversions, Uploads. Or ask us to automate it.'),
  ('bid', 'Let it bid on booked leads, not form fills', 'Google then looks for more people like your best leads.'),
 ]),
]

body = f"""
<section class="band"><div class="wrap"><h2>Three things, every enquiry</h2><div class="cards">
<div class="card"><span class="num">1</span><h3>Log it as it lands</h3><p class="mute" style="margin:0">Time in, and which channel sent it.</p></div>
<div class="card"><span class="num">2</span><h3>Time the reply</h3><p class="mute" style="margin:0">Minutes from in to replied. Faster wins.</p></div>
<div class="card"><span class="num">3</span><h3>Score the lead</h3><p class="mute" style="margin:0">1, 2 or 3. So you see which channel sends good ones.</p></div>
</div></div></section>

<section class="band alt" id="sheet"><div class="wrap"><h2>Build your <em>lead log</em></h2>
<p class="mute">Tap the places your enquiries come from. The sheet updates.</p>
<div class="chips" role="group" aria-label="Your channels">{''.join(f'<button class="chip" aria-pressed="{str(c in ON).lower()}" data-ch="{c}">{c}</button>' for c in CHANNELS)}</div>
<div style="display:grid;gap:24px">
<div>{sheetbox('s-log', '1 · Paste into cell A1 of a new Google Sheet')}<p class="mute" style="margin-top:10px">3 example rows. Type over them. The blue column works out the reply minutes.</p></div>
<div>{sheetbox('s-sum', '2 · Paste into cell I1, same sheet')}<p class="mute" style="margin-top:10px">Your channel summary. The blue cells fill in as you log.</p></div>
</div></div></section>

<section class="band" id="calc"><div class="wrap"><h2>Which channel sends <em>good</em> leads?</h2>
<p class="mute">Last month, per channel: how many enquiries, and how many booked. <span class="tag">Example filled in. Type over it.</span></p>
<div class="grid2"><div class="card" id="c-rows"></div><div class="card" id="c-out" aria-live="polite"></div></div>
</div></section>

<section class="band alt"><div class="wrap">
<div class="rule">{I['flag']}<span>Judge a channel by the leads it books, not by how many it sends.</span></div>
</div></section>

<section class="band" id="list"><div class="wrap" style="max-width:760px"><h2>The setup <em>checklist</em></h2>
{checklist('speed', [(h, [(i, t, s) for i, t, s in items]) for h, items in STEPS])}
</div></section>
"""

script = """
{
  const CH = %s, EX = %s, KEY = 'lm-speed-' + location.pathname;
  let st = {}; try { st = JSON.parse(localStorage.getItem(KEY) || '{}'); } catch {}
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(st)); } catch {} };
  const on = () => [...document.querySelectorAll('.chip[data-ch]')].filter(c => c.getAttribute('aria-pressed') === 'true').map(c => c.dataset.ch);
  if (st.on) document.querySelectorAll('.chip[data-ch]').forEach(c => c.setAttribute('aria-pressed', String(st.on.includes(c.dataset.ch))));
  const T = '\\t', esc = t => String(t).replace(/[&<>]/g, m => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' })[m]);
  const show = (id, lines) => { document.getElementById(id).textContent = lines.join('\\n');
    const [hd, ...rs] = lines.map(l => l.split(T));
    document.getElementById(id + '-v').innerHTML = '<table><tr>' + hd.map(h => '<th>' + esc(h) + '</th>').join('') + '</tr>'
      + rs.map(r => '<tr>' + r.map(c => c[0] === '=' ? '<td class="f">auto</td>' : '<td>' + esc(c) + '</td>').join('') + '</tr>').join('') + '</table>'; };
  const sheet = () => {
    const chs = on().length ? on() : ['Website form'];
    const ex = [['Jo Smith', '10/12/2026 08:02', '10/12/2026 08:06', 3, 'Y'], ['Sam Patel', '10/12/2026 11:40', '10/12/2026 14:05', 2, 'N'], ['Alex Reed', '10/12/2026 16:15', '10/12/2026 16:31', 1, 'N']];
    const log = [['Name', 'Came in', 'Replied', 'Minutes to reply', 'Channel', 'Score 1-3', 'Booked Y/N'].join(T)]
      .concat(ex.map((r, i) => [r[0], r[1], r[2], `=IF(C${i + 2}="","",ROUND((C${i + 2}-B${i + 2})*1440))`, chs[i %% chs.length], r[3], r[4]].join(T)));
    show('s-log', log);
    const sum = [['Channel', 'Enquiries', 'Avg minutes to reply', 'Avg score', 'Booked'].join(T)]
      .concat(chs.map(c => [c, `=COUNTIF(E:E,"${c}")`, `=IFERROR(ROUND(AVERAGEIF(E:E,"${c}",D:D)),"")`, `=IFERROR(ROUND(AVERAGEIF(E:E,"${c}",F:F),1),"")`, `=COUNTIFS(E:E,"${c}",G:G,"Y")`].join(T)));
    show('s-sum', sum);
  };
  const rows = document.getElementById('c-rows'), out = document.getElementById('c-out');
  const calc = () => {
    const chs = on();
    rows.innerHTML = chs.length ? '<div style="display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr) minmax(0,1fr);gap:8px 10px;align-items:end"><b style="font-size:14px">Channel</b><b style="font-size:14px">Enquiries</b><b style="font-size:14px">Booked</b>'
      + chs.map((c, i) => { const v = (st.n || {})[c] || EX[c] || [0, 0];
        return `<span style="align-self:center">${c}</span><input type="number" min="0" inputmode="numeric" aria-label="${c} enquiries" data-c="${c}" data-k="0" value="${v[0]}"><input type="number" min="0" inputmode="numeric" aria-label="${c} booked" data-c="${c}" data-k="1" value="${v[1]}">`; }).join('') + '</div>'
      : '<p class="mute" style="margin:0">Tap your channels above first.</p>';
    rows.querySelectorAll('input').forEach(x => x.addEventListener('input', () => { st.n = st.n || {}; const c = x.dataset.c; st.n[c] = st.n[c] || ((EX[c] || [0, 0]).slice()); st.n[c][+x.dataset.k] = Math.max(0, +x.value || 0); save(); draw(); }));
    draw();
  };
  const draw = () => {
    const r = on().map(c => { const v = (st.n || {})[c] || EX[c] || [0, 0]; return { c, e: v[0], b: Math.min(v[1], v[0]) }; }).filter(x => x.e > 0).map(x => ({ ...x, p: x.b / x.e })).sort((a, b) => b.p - a.p);
    if (!r.length) { out.innerHTML = '<p class="mute" style="margin:0">Add some numbers to see your best channel.</p>'; return; }
    const best = r[0], most = r.slice().sort((a, b) => b.e - a.e)[0];
    out.innerHTML = '<p class="mute" style="margin:0 0 4px">Your best channel</p><div class="big" style="font-size:clamp(30px,5vw,44px)">' + best.c + '</div>'
      + '<p style="margin:6px 0 18px">Books <b>1 in ' + (best.b ? Math.round(best.e / best.b) : '-') + '</b> of its enquiries.</p>'
      + r.map(x => '<div style="margin-bottom:10px"><div style="display:flex;justify-content:space-between;gap:10px;font-size:15px"><span>' + x.c + '</span><b>' + Math.round(x.p * 100) + '%%</b></div><div class="prog" style="margin:4px 0 0"><i style="width:' + Math.round(x.p * 100) + '%%"></i></div></div>').join('')
      + (most.c !== best.c ? '<p class="mute" style="margin:14px 0 0">' + most.c + ' sends the most. ' + best.c + ' books the best.</p>' : '');
  };
  document.querySelectorAll('.chip[data-ch]').forEach(c => c.addEventListener('chip', () => { st.on = on(); save(); sheet(); calc(); }));
  sheet(); calc();
}
""" % (json.dumps(CHANNELS), json.dumps(EXAMPLE))

html = page(b,
  title='The reply speed and lead score checklist', kw='SPEED',
  search='A free AB Systems checklist to set up reply speed tracking and lead scoring by channel: a Google Sheets lead log with reply-minute formulas, a channel summary, a calculator for which channel books best, and steps to send lead scores back to Google Ads.',
  h1='The reply speed and lead score <em>checklist</em>',
  sub='Time every reply. Score every lead by where it came from. Then spend where the good ones are.',
  picture=HERO, body=body, script=script)
html = html.replace('</head>', CSS + '</head>', 1)
open(os.path.join(HERE, 'index.html'), 'w').write(html)
print('index.html', len(html))
