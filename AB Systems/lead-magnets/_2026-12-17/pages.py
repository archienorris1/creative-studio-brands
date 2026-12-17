"""AB Systems lead magnets, 17 Dec 2026: LEAK, CALLS, WRAPPED, HANDOFF, SETTER.
Built with the content-lead-magnet kit (shell.py on sys.path). build(KW, workspace) -> html.
Each workspaces/AB Systems/lead-magnets/<KW>/page.py calls this and writes its index.html.
"""
from shell import Brand, page, code, checklist, ICON

X = '<span class="tag">Example filled in. Type over it.</span>'
SEARCH = {
 'LEAK': 'A two-minute calculator that finds where enquiries drop off in a small business. Enter your last ten enquiries at each stage and it shows the biggest drop and the first fix. Funnel bars in cream, ink and cobalt.',
 'CALLS': 'An eight-question scorecard on whether an AI receptionist is worth it for a small business, with a live verdict and the five things it must do after the call. Cream, ink and cobalt.',
 'WRAPPED': 'A year-in-review card builder for a small business: five numbers in, a shareable year card out, plus the biggest drop and one fix for January. Like a music app year recap, for enquiries.',
 'HANDOFF': 'A won-job handover sheet builder: pick a business type, tick the fields, copy a sheet the delivery team fills before day one. Plus steps to make a CRM fill it automatically.',
 'SETTER': 'A live sales setter board on sample data: lead timers since enquiry, booked versus shown calls, follow-ups due and notes for the closer, plus a copyable show-up message sequence.',
}

EXTRA = """<style>.check.keep input:checked+span{color:inherit;text-decoration:none}.check.keep input:not(:checked)+span{color:var(--mute);text-decoration:line-through}

.lk-row{display:grid;grid-template-columns:minmax(0,9em) minmax(0,1fr) 3.2em;gap:12px;align-items:center;margin-bottom:12px}
.lk-row input{text-align:center;font-weight:600}
.lk-bar{height:34px;border-radius:9px;background:var(--line);overflow:hidden}
.lk-bar i{display:block;height:100%;background:var(--accf);border-radius:9px;transition:width .3s}
.lk-row.hit .lk-bar i{background:repeating-linear-gradient(135deg,var(--accf) 0 10px,color-mix(in srgb,var(--accf) 70%,#fff) 10px 20px)}
.lk-pc{font:600 15px/1 var(--mono,inherit);color:var(--mute);text-align:right}
.lk-drop{font-size:14px;color:var(--acc);font-weight:600;margin:-6px 0 10px calc(9em + 12px)}
.verdict{border-radius:18px;padding:22px;background:var(--strip);color:var(--onstrip)}
.verdict .big{color:#8C96FF}
.q{display:flex;justify-content:space-between;gap:14px;align-items:center;border-top:1px solid var(--line);padding:12px 0;flex-wrap:wrap}
.q .chips{margin:0}
.meter{display:flex;gap:6px;margin:10px 0 4px}.meter i{flex:1;height:10px;border-radius:9px;background:color-mix(in srgb,var(--onstrip) 25%,var(--strip))}.meter i.on{background:#8C96FF}
.yc{max-width:380px;margin:0 auto;aspect-ratio:9/16;border-radius:28px;background:var(--strip);color:#F3F0E9;padding:28px 24px;display:flex;flex-direction:column;gap:14px;box-shadow:0 20px 50px rgba(0,0,0,.18)}
.yc .t{font:600 14px/1 var(--mono,inherit);color:#8C96FF}
.yc h3{font-size:28px;line-height:1.1;margin:0}
.yc .n{display:flex;justify-content:space-between;align-items:baseline;border-top:1px solid #3a3b3a;padding-top:10px}
.yc .n b{font-size:34px;letter-spacing:-.02em}
.yc .n span{color:#c9c6bf;font-size:15px}
.yc .lk{margin-top:auto;background:#2B3CF1;border-radius:16px;padding:14px 16px}
.yc .lk small{display:block;opacity:.8;font-size:13px}
.tbl{width:100%;border-collapse:collapse;font-size:15px}
.tbl th{text-align:left;color:var(--mute);font-weight:500;padding:8px 6px;border-bottom:1px solid var(--line)}
.tbl td{padding:10px 6px;border-bottom:1px solid var(--line);vertical-align:middle}
.tbl tr{cursor:pointer}.tbl tr.sel td{background:var(--soft)}
.age{font:600 14px/1 var(--mono,inherit);padding:6px 8px;border-radius:7px;display:inline-block;background:var(--soft);color:var(--acc)}
.age.hot{background:#e9e4da;color:#191A19}.age.cold{background:#191A19;color:#F3F0E9}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(9em,1fr));gap:12px;margin-bottom:18px}
.kpis .card b{display:block;font-size:30px;letter-spacing:-.02em;color:var(--acc)}
.mini{min-height:36px;padding:0 12px;border-radius:9px;border:1.5px solid var(--line);background:var(--card);color:var(--ink);font:600 14px/1 inherit;cursor:pointer}
@media(max-width:600px){.lk-row{grid-template-columns:minmax(0,7em) minmax(0,1fr) 2.8em}.lk-drop{margin-left:0}.tbl .hide{display:none}}
</style>"""


def svg_leak():
    return """<svg viewBox="0 0 520 300" role="img" aria-label="Enquiries flowing through five stages with a leak between quoted and chased" style="width:100%;height:auto">
<g font-family="inherit" font-size="15" fill="var(--ink)">
<rect x="20" y="30" width="470" height="34" rx="9" fill="var(--accf)"/><text x="30" y="52" fill="#fff" font-weight="600">10 came in</text>
<rect x="20" y="78" width="330" height="34" rx="9" fill="var(--accf)"/><text x="30" y="100" fill="#fff" font-weight="600">7 replied same day</text>
<rect x="20" y="126" width="235" height="34" rx="9" fill="var(--accf)"/><text x="30" y="148" fill="#fff" font-weight="600">5 quoted</text>
<rect x="20" y="174" width="95" height="34" rx="9" fill="var(--strip)"/><text x="30" y="196" fill="#F3F0E9" font-weight="600">2 chased</text>
<rect x="20" y="222" width="48" height="34" rx="9" fill="var(--strip)"/><text x="80" y="244" font-weight="600">1 won</text>
<path d="M255 160 C 300 170, 330 190, 330 215" stroke="var(--acc)" stroke-width="3" fill="none" stroke-dasharray="6 6"/>
<path d="M330 222 c-9 14-9 22 0 27 9-5 9-13 0-27z" fill="var(--acc)"/>
<text x="350" y="240" fill="var(--acc)" font-weight="700">your leak</text>
<text x="20" y="290" fill="var(--mute)" font-size="13">Example</text></g></svg>"""


def leak(b):
    stages = [('in', 'Came in', 10), ('rep', 'Replied same day', 7), ('quo', 'Quoted or booked', 5), ('cha', 'Chased after quote', 2), ('won', 'Won', 1)]
    rows = ''.join(f'<div class="lk-row" id="r-{k}"><label class="f" for="n-{k}" style="margin:0">{t}</label><div class="lk-bar"><i></i></div><span class="lk-pc"></span></div>'
                   f'<input type="number" min="0" max="999" inputmode="numeric" id="n-{k}" value="{v}" aria-label="{t}" style="max-width:7em;margin:-4px 0 14px">' for k, t, v in stages)
    body = f"""{EXTRA}
<section class="band"><div class="wrap grid2">
<div><h2>Put in your last <em>10</em> enquiries</h2><p class="mute">Count each stage. Rough is fine.</p>{X}<div style="margin-top:16px">{rows}</div></div>
<div><div class="verdict" aria-live="polite"><p class="mute" style="margin:0">Your biggest drop</p><div class="big" id="v-big">5 to 2</div><h3 id="v-where" style="margin-top:10px">Between quoted and chased</h3><p id="v-fix" style="margin:0"></p></div>
<div style="margin-top:16px">{code('rep', 'Your leak report', '')}</div></div>
</div></section>
<section class="band alt"><div class="wrap"><h2>The first fix for each <em>leak</em></h2><div class="cards" id="fixes"></div></div></section>
<section class="band"><div class="wrap"><div class="rule">{ICON['flag']}<span>Fix one step at a time. The biggest drop first, then count again in a month.</span></div></div></section>"""
    script = """
{const S=[['in','Came in'],['rep','Replied same day'],['quo','Quoted or booked'],['cha','Chased after quote'],['won','Won']];
const FIX={rep:['Reply faster','Answer within 15 minutes. One useful question, then offer a time.'],
quo:['Quote the same day','Keep a template for your three most common jobs. Send it before you finish for the day.'],
cha:['Chase every quote','Every quote gets a chase date: day 2, day 5, day 10. Put it in the diary when you send it.'],
won:['Win the chased ones','Second chase is a call, not an email. Ask what is stopping them.']};
const $=i=>document.getElementById(i),K='lm-leak';
let saved={};try{saved=JSON.parse(localStorage.getItem(K)||'{}')}catch{}
S.forEach(([k])=>{if(saved[k]!=null)$('n-'+k).value=saved[k]});
document.getElementById('fixes').innerHTML=S.slice(1).map(([k,t],i)=>`<div class="card" id="f-${k}"><span class="num">${i+1}</span><h3>${FIX[k][0]}</h3><p class="mute" style="margin:0">${FIX[k][1]}</p></div>`).join('');
function draw(){const v=S.map(([k])=>Math.max(0,+$('n-'+k).value||0)),top=Math.max(v[0],1);let best=1,drop=-1;
S.forEach(([k],i)=>{$('r-'+k).querySelector('i').style.width=Math.min(100,100*v[i]/top)+'%';$('r-'+k).querySelector('.lk-pc').textContent=Math.round(100*v[i]/top)+'%';$('r-'+k).classList.remove('hit');
 if(i){const d=v[i-1]?(v[i-1]-v[i])/v[i-1]:0;if(d>drop){drop=d;best=i}}});
$('r-'+S[best][0]).classList.add('hit');document.querySelectorAll('#fixes .card').forEach(c=>c.style.outline='');$('f-'+S[best][0]).style.outline='3px solid var(--accf)';
$('v-big').textContent=v[best-1]+' to '+v[best];$('v-where').textContent='Between '+S[best-1][1].toLowerCase()+' and '+S[best][1].toLowerCase();
$('v-fix').textContent='First fix: '+FIX[S[best][0]][1];
$('rep').textContent='My leak report\\n'+S.map(([k,t],i)=>t+': '+v[i]).join('\\n')+'\\n\\nBiggest drop: '+S[best-1][1]+' to '+S[best][1]+' ('+v[best-1]+' to '+v[best]+')\\nFirst fix: '+FIX[S[best][0]][0]+'. '+FIX[S[best][0]][1];
const o={};S.forEach(([k],i)=>o[k]=v[i]);try{localStorage.setItem(K,JSON.stringify(o))}catch{}}
S.forEach(([k])=>$('n-'+k).addEventListener('input',draw));draw();}"""
    return page(b, title='The leak finder', search=SEARCH['LEAK'], kw='LEAK', h1='Find your <em>leak</em> in two minutes',
                sub='Before you buy any AI tool, see where your enquiries go quiet.', picture=svg_leak(), body=body, script=script)


def svg_calls():
    return """<svg viewBox="0 0 520 300" role="img" aria-label="A phone call answered, then a booking, then a question mark over what happens next" style="width:100%;height:auto">
<g font-family="inherit" font-size="15" font-weight="600">
<rect x="20" y="70" width="110" height="160" rx="22" fill="var(--strip)"/><rect x="58" y="206" width="34" height="6" rx="3" fill="#F3F0E9"/>
<path d="M58 118c6 18 18 30 36 36l9-9 15 6v15c-36 3-66-27-69-63h15l6 15z" fill="#8C96FF"/>
<text x="20" y="260" fill="var(--ink)">Call answered</text>
<path d="M145 150h60" stroke="var(--ink)" stroke-width="4"/><path d="M196 140l12 10-12 10" fill="none" stroke="var(--ink)" stroke-width="4"/>
<rect x="215" y="90" width="120" height="120" rx="16" fill="var(--card)" stroke="var(--line)" stroke-width="2"/><rect x="215" y="90" width="120" height="28" rx="14" fill="var(--strip)"/>
<circle cx="295" cy="170" r="16" fill="var(--accf)"/><text x="215" y="240" fill="var(--ink)">Booked</text>
<path d="M350 150h60" stroke="var(--ink)" stroke-width="4" stroke-dasharray="6 6"/>
<circle cx="455" cy="150" r="42" fill="none" stroke="var(--acc)" stroke-width="5" stroke-dasharray="8 8"/><text x="443" y="162" font-size="34" fill="var(--acc)">?</text>
<text x="400" y="225" fill="var(--acc)">Then what?</text></g></svg>"""


def calls(b):
    qs = [('n1', 'need', 'Do you miss calls most weeks?'), ('n2', 'need', 'Do missed callers usually not ring back?'),
          ('n3', 'need', 'Do most calls ask the same few things?'), ('n4', 'need', 'Do calls come in out of hours?'),
          ('r1', 'ready', 'Does every enquiry land in one place?'), ('r2', 'ready', 'Does someone check new bookings the same day?'),
          ('r3', 'ready', 'Can you send a quote within a day?'), ('r4', 'ready', 'Does every enquiry get chased if it doesn\u2019t book?')]
    def block(kind, title):
        return f'<h3 style="margin-top:20px">{title}</h3>' + ''.join(
            f'<div class="q"><span>{t}</span><div class="chips" data-single id="q-{i}"><button class="chip" aria-pressed="false" data-v="1">Yes</button><button class="chip" aria-pressed="false" data-v="0">No</button></div></div>'
            for i, k, t in qs if k == kind)
    must = [('chat', 'Send a summary', 'To the right person, straight away. Name, need, when.'), ('doc', 'Create the job', 'In the system you already use, not a voicemail inbox.'),
            ('phone', 'Text the caller', 'A confirmation with what happens next.'), ('clock', 'Chase if no booking', 'Same day, then two days later.'),
            ('chart', 'Log the source', 'Where the call came from, so you know what to spend on.')]
    cards = ''.join(f'<div class="card"><div class="ico">{ICON[i]}</div><h3>{h}</h3><p class="mute" style="margin:0">{t}</p></div>' for i, h, t in must)
    ask = ('Questions to ask any AI receptionist provider\n\n1. Where does the call summary go, and how fast?\n2. Can it create the job in my system, or only my calendar?\n'
           '3. Can it text the caller after the call?\n4. What happens when it can\u2019t answer? Who gets the call?\n5. Can I hear every call back?\n6. What does it cost per month, per call and to leave?')
    body = f"""{EXTRA}
<section class="band"><div class="wrap grid2">
<div><h2>Answer <em>8</em> questions</h2><p class="mute">Tap yes or no. Your verdict updates as you go.</p><p><span class="tag">Example answers in. Tap to change.</span></p>
{block('need', 'Do you need one?')}{block('ready', 'Are you ready for what happens after the call?')}</div>
<div style="position:sticky;top:16px"><div class="verdict" aria-live="polite"><p class="mute" style="margin:0">Your verdict</p><div class="big" id="vd" style="font-size:clamp(32px,5vw,48px)">Answer the questions</div>
<p style="margin:12px 0 0">Need</p><div class="meter" id="m-need"><i></i><i></i><i></i><i></i></div><p style="margin:8px 0 0">Ready after the call</p><div class="meter" id="m-ready"><i></i><i></i><i></i><i></i></div>
<p id="vt" style="margin:14px 0 0"></p></div></div>
</div></section>
<section class="band alt"><div class="wrap"><h2>5 things it must do <em>after</em> the call</h2><div class="cards">{cards}</div></div></section>
<section class="band"><div class="wrap grid2"><div><h2>Ask before you sign</h2><p class="mute">BT and others now sell AI receptionists. Answering is the easy bit. Ask about the rest.</p></div>{code('ask', 'Provider questions', ask)}</div></section>
<section class="band" style="padding-top:0"><div class="wrap"><div class="rule">{ICON['flag']}<span>If a booking lands where nobody looks, you\u2019ve just lost the job faster.</span></div></div></section>"""
    script = """
{const ids=['n1','n2','n3','n4','r1','r2','r3','r4'],K='lm-calls',$=i=>document.getElementById(i);let s=null;try{s=JSON.parse(localStorage.getItem(K)||'null')}catch{}if(!s||!Object.values(s).some(x=>x!==null))s={n1:1,n2:1,n3:1,n4:0,r1:0,r2:1,r3:1,r4:0};
ids.forEach(i=>{if(s[i]!=null)$('q-'+i).querySelectorAll('.chip').forEach(c=>c.setAttribute('aria-pressed',c.dataset.v===String(s[i])?'true':'false'))});
function val(i){const c=$('q-'+i).querySelector('[aria-pressed=true]');return c?+c.dataset.v:null}
function draw(){const v={};ids.forEach(i=>v[i]=val(i));const need=ids.slice(0,4).filter(i=>v[i]===1).length,ready=ids.slice(4).filter(i=>v[i]===1).length,done=ids.filter(i=>v[i]!==null).length;
[['m-need',need],['m-ready',ready]].forEach(([m,n])=>$(m).querySelectorAll('i').forEach((x,j)=>x.classList.toggle('on',j<n)));
let h='Answer the questions',t=done+' of 8 answered.';
if(done>=4){if(need<2){h='Not yet';t='Voicemail plus an instant text-back covers you for now. Spend the money elsewhere.'}
else if(ready<3){h='Fix the after-call first';t='You need one, but jobs would still die after the call. Get the five things below in place, then buy.'}
else{h='Get one';t='You miss enough calls, and the after-call is ready. Ask the provider questions below before you sign.'}}
$('vd').textContent=h;$('vt').textContent=t;try{localStorage.setItem(K,JSON.stringify(v))}catch{}}
document.addEventListener('chip',draw);draw();}"""
    return page(b, title='AI receptionist scorecard', search=SEARCH['CALLS'], kw='CALLS', h1='Should <em>AI</em> answer your phone?',
                sub='Eight questions. A straight answer, and what it must do after the call.', picture=svg_calls(), body=body, script=script)


def svg_wrapped():
    return """<svg viewBox="0 0 520 300" role="img" aria-label="A year card on a phone showing enquiries, replies and jobs won" style="width:100%;height:auto">
<g font-family="inherit" font-weight="600">
<rect x="180" y="10" width="160" height="280" rx="26" fill="var(--strip)"/>
<text x="200" y="48" font-size="13" fill="#8C96FF">YOUR 2026</text>
<text x="200" y="88" font-size="30" fill="#F3F0E9">240</text><text x="200" y="106" font-size="12" fill="#c9c6bf">enquiries</text>
<rect x="200" y="122" width="120" height="10" rx="5" fill="#F3F0E9"/><rect x="200" y="140" width="84" height="10" rx="5" fill="#F3F0E9" opacity=".7"/><rect x="200" y="158" width="52" height="10" rx="5" fill="#F3F0E9" opacity=".45"/><rect x="200" y="176" width="26" height="10" rx="5" fill="#8C96FF"/>
<rect x="196" y="214" width="128" height="58" rx="14" fill="#2B3CF1"/><text x="208" y="238" font-size="11" fill="#fff" opacity=".8">Fix in January</text><text x="208" y="258" font-size="12.5" fill="#fff">Chase quotes</text>
<text x="40" y="150" font-size="15" fill="var(--mute)">Example</text>
<path d="M60 160 q60 40 110 10" stroke="var(--acc)" stroke-width="3" fill="none" stroke-dasharray="5 6"/></g></svg>"""


def wrapped(b):
    f = [('w-in', 'Enquiries this year', 240), ('w-rep', 'Replied the same day', 150), ('w-quo', 'Quoted or booked', 96), ('w-won', 'Won', 38)]
    fields = ''.join(f'<div class="fld"><label class="f" for="{i}">{t}</label><input type="number" inputmode="numeric" min="0" id="{i}" value="{v}"></div>' for i, t, v in f)
    body = f"""{EXTRA}
<section class="band"><div class="wrap grid2">
<div><h2>Five numbers. Your <em>year</em>.</h2><p class="mute">Use your inbox, CRM or a rough count.</p>{X}<div style="margin-top:16px">{fields}
<div class="fld"><label class="f" for="w-src">Where most of your wins came from</label><input type="text" id="w-src" value="Google reviews"></div>
<div class="fld"><label class="f" for="w-name">Business name (for the card)</label><input type="text" id="w-name" value="Your business"></div></div></div>
<div><div class="yc" id="card" aria-live="polite"><span class="t">YOUR 2026 WRAPPED</span><h3 id="c-name">Your business</h3>
<div class="n"><b id="c-in"></b><span>enquiries</span></div><div class="n"><b id="c-rep"></b><span>replied same day</span></div>
<div class="n"><b id="c-won"></b><span>won</span></div><div class="n"><b id="c-src" style="font-size:22px"></b><span>top source</span></div>
<div class="lk"><small>Biggest drop</small><b id="c-drop"></b><small style="margin-top:8px">Fix in January</small><b id="c-fix"></b></div></div>
<p class="mute" style="text-align:center;margin-top:12px">Screenshot it, or copy it as text below.</p>{code('wtxt', 'Your year as text', '')}</div>
</div></section>
<section class="band alt"><div class="wrap"><div class="cards">
<div class="card"><span class="num">1</span><h3>Reply rate</h3><p class="mute" style="margin:0">Under 70% same day? Reply speed is your January job.</p></div>
<div class="card"><span class="num">2</span><h3>Replied to won</h3><p class="mute" style="margin:0">The gap between these two is where next year\u2019s growth sits.</p></div>
<div class="card"><span class="num">3</span><h3>Top source</h3><p class="mute" style="margin:0">Spend more time and money where your winners came from.</p></div></div></div></section>"""
    script = """
{const $=i=>document.getElementById(i),ids=['w-in','w-rep','w-quo','w-won','w-src','w-name'],K='lm-wrapped';let s={};try{s=JSON.parse(localStorage.getItem(K)||'{}')}catch{}
ids.forEach(i=>{if(s[i]!=null)$(i).value=s[i]});
const P=(a,b)=>b?Math.round(100*a/b):0;
function draw(){const n=['w-in','w-rep','w-quo','w-won'].map(i=>Math.max(0,+$(i).value||0)),[a,r,q,w]=n;
$('c-name').textContent=$('w-name').value||'Your business';$('c-in').textContent=a;$('c-rep').textContent=P(r,a)+'%';$('c-won').textContent=w;$('c-src').textContent=$('w-src').value||'-';
const st=[['Came in to replied',a,r,'Reply within 15 minutes, every time.'],['Replied to quoted',r,q,'Quote the same day from a template.'],['Quoted to won',q,w,'Chase every quote on day 2, 5 and 10.']];
let b=st[0],bd=-1;st.forEach(x=>{const d=x[1]?(x[1]-x[2])/x[1]:0;if(d>bd){bd=d;b=x}});
$('c-drop').textContent=b[0]+' ('+b[1]+' to '+b[2]+')';$('c-fix').textContent=b[3];
$('wtxt').textContent=($('w-name').value||'Your business')+': 2026 Wrapped\\nEnquiries: '+a+'\\nReplied same day: '+r+' ('+P(r,a)+'%)\\nQuoted or booked: '+q+'\\nWon: '+w+' ('+P(w,a)+'% of enquiries)\\nTop source: '+($('w-src').value||'-')+'\\nBiggest drop: '+b[0]+'\\nFix in January: '+b[3];
const o={};ids.forEach(i=>o[i]=$(i).value);try{localStorage.setItem(K,JSON.stringify(o))}catch{}}
ids.forEach(i=>$(i).addEventListener('input',draw));draw();}"""
    return page(b, title='Your 2026 Wrapped builder', search=SEARCH['WRAPPED'], kw='WRAPPED', h1='Your business\u2019s 2026 <em>Wrapped</em>',
                sub='Five numbers in. Your year card out, plus what to fix in January.', picture=svg_wrapped(), body=body, script=script)


def svg_handoff():
    return """<svg viewBox="0 0 520 300" role="img" aria-label="Sales hands a filled sheet to delivery before day one" style="width:100%;height:auto">
<g font-family="inherit" font-size="15" font-weight="600">
<rect x="20" y="100" width="130" height="90" rx="16" fill="var(--strip)"/><text x="58" y="152" fill="#F3F0E9">Sales</text>
<rect x="370" y="100" width="130" height="90" rx="16" fill="var(--strip)"/><text x="398" y="152" fill="#F3F0E9">Delivery</text>
<rect x="195" y="60" width="130" height="170" rx="12" fill="var(--card)" stroke="var(--line)" stroke-width="2"/>
<g fill="var(--accf)"><rect x="210" y="82" width="14" height="14" rx="3"/><rect x="210" y="112" width="14" height="14" rx="3"/><rect x="210" y="142" width="14" height="14" rx="3"/><rect x="210" y="172" width="14" height="14" rx="3"/></g>
<g fill="var(--line)"><rect x="232" y="85" width="78" height="8" rx="4"/><rect x="232" y="115" width="62" height="8" rx="4"/><rect x="232" y="145" width="70" height="8" rx="4"/><rect x="232" y="175" width="54" height="8" rx="4"/></g>
<path d="M152 145h38M330 145h36" stroke="var(--acc)" stroke-width="4"/><path d="M356 135l12 10-12 10" fill="none" stroke="var(--acc)" stroke-width="4"/>
<text x="205" y="260" fill="var(--acc)">Before day one</text></g></svg>"""


def handoff(b):
    core = [('who', 'Client and main contact', 'Name, role, best way to reach them'), ('bought', 'What they bought', 'In their words, not ours'),
            ('dates', 'Promised dates', 'Anything sales said yes to'), ('spoke', 'Who they spoke to', 'And what was promised on each call'),
            ('care', 'What they care about most', 'The reason they said yes'), ('worry', 'Worries or red flags', 'What nearly stopped the sale'),
            ('access', 'Access needed', 'Who sends it and how. Never passwords in this sheet'), ('first', 'First step and date', 'What happens on day one, and who does it')]
    extra = {'Trades and home services': [('site', 'Site address and access', 'Parking, keys, pets'), ('mat', 'Materials or finish chosen', 'Photos if they sent any')],
             'Agency or marketing': [('goal', 'The number they want to move', 'Leads, sales, bookings'), ('assets', 'Brand assets and approvals', 'Who signs off')],
             'Consultancy or coaching': [('outcome', 'The outcome they want', 'In 90 days, in their words'), ('tried', 'What they have tried before', 'So you don\u2019t repeat it')],
             'Clinic or salon': [('pref', 'Preferences for the first visit', 'Time of day, who they see'), ('note', 'Anything the team must know first', 'Kept to what the visit needs')]}
    types = list(extra)
    chips = ''.join(f'<button class="chip" aria-pressed="{"true" if i == 0 else "false"}" data-t="{t}">{t}</button>' for i, t in enumerate(types))
    crm = checklist('handoff', [('Make your CRM fill it', [('s1', 'Add these fields to the deal', 'Sales fills them during the calls, not after'),
        ('s2', 'Trigger on "Won"', 'When the deal moves to Won, create a task for delivery'), ('s3', 'Attach the sheet to the task', 'Owner named, due before day one'),
        ('s4', 'Text the client', 'Who their contact is now, and what happens next'), ('s5', 'Check one a week', 'Did delivery have to ask the client anything twice?')])])
    import json as _j
    body = f"""{EXTRA}
<section class="band"><div class="wrap grid2">
<div><h2>Build your <em>handover</em> sheet</h2><p class="mute">Pick your business. Untick what you don\u2019t need.</p>
<div class="chips" data-single id="types">{chips}</div><ul class="check keep" id="fields"></ul></div>
<div style="position:sticky;top:16px">{code('sheet', 'Won-job handover sheet', '')}</div>
</div></section>
<section class="band alt"><div class="wrap grid2"><div><h2>Then make it <em>fill itself</em></h2><p class="mute">Ticks are saved on this device.</p></div><div>{crm}</div></div></section>
<section class="band"><div class="wrap"><div class="rule">{ICON['flag']}<span>If delivery has to ring the client to ask what sales already knows, the sheet failed.</span></div></div></section>
<script>window.HO={_j.dumps({'core': core, 'extra': extra})}</script>"""
    script = """
{const $=i=>document.getElementById(i),K='lm-handoff-f';let off={};try{off=JSON.parse(localStorage.getItem(K)||'{}')}catch{}
function type(){return document.querySelector('#types [aria-pressed=true]')?.dataset.t||Object.keys(HO.extra)[0]}
function list(){return HO.core.concat(HO.extra[type()])}
function fields(){$('fields').innerHTML=list().map(([k,t,s])=>`<li><label><input type="checkbox" data-k="${k}" ${off[k]?'':'checked'}><span>${t}<small>${s}</small></span></label></li>`).join('');sheet()}
function sheet(){const on=list().filter(([k])=>!off[k]);$('sheet').textContent='WON-JOB HANDOVER ('+type()+')\\nFill before day one. Delivery reads this first.\\n\\n'+on.map(([k,t,s])=>t+':\\n  ('+s+')\\n  ').join('\\n')}
$('fields').addEventListener('change',e=>{const k=e.target.dataset.k;if(!k)return;off[k]=!e.target.checked;try{localStorage.setItem(K,JSON.stringify(off))}catch{}sheet()});
document.addEventListener('chip',e=>{if(e.target.closest('#types'))fields()});fields();}"""
    return page(b, title='Won-job handover sheet', search=SEARCH['HANDOFF'], kw='HANDOFF', h1='Hand over every <em>won</em> job, nothing lost',
                sub='Everything your team needs before day one, in one sheet.', picture=svg_handoff(), body=body, script=script)


def svg_setter():
    return """<svg viewBox="0 0 520 300" role="img" aria-label="A setter board with lead timers, booked and shown calls" style="width:100%;height:auto">
<g font-family="inherit" font-size="14" font-weight="600">
<rect x="10" y="20" width="500" height="260" rx="18" fill="var(--card)" stroke="var(--line)" stroke-width="2"/>
<rect x="30" y="40" width="140" height="70" rx="12" fill="var(--soft)"/><text x="44" y="70" fill="var(--acc)" font-size="26">5 of 6</text><text x="44" y="96" fill="var(--mute)">showed</text>
<rect x="185" y="40" width="140" height="70" rx="12" fill="var(--soft)"/><text x="199" y="70" fill="var(--acc)" font-size="26">2h</text><text x="199" y="96" fill="var(--mute)">to first call</text>
<rect x="340" y="40" width="150" height="70" rx="12" fill="var(--strip)"/><text x="354" y="70" fill="#8C96FF" font-size="26">2</text><text x="354" y="96" fill="#F3F0E9">follow-ups due</text>
<g fill="var(--line)"><rect x="30" y="134" width="300" height="12" rx="6"/><rect x="30" y="174" width="260" height="12" rx="6"/><rect x="30" y="214" width="280" height="12" rx="6"/></g>
<rect x="420" y="130" width="70" height="22" rx="7" fill="var(--soft)"/><text x="432" y="146" fill="var(--acc)">2m</text>
<rect x="420" y="170" width="70" height="22" rx="7" fill="#e9e4da"/><text x="432" y="186" fill="#191A19">38m</text>
<rect x="420" y="210" width="70" height="22" rx="7" fill="var(--strip)"/><text x="432" y="226" fill="#F3F0E9">5h</text>
<text x="30" y="262" fill="var(--mute)" font-size="13">Sample data</text></g></svg>"""


def setter(b):
    seq = ('Show-up sequence: from the yes to the call\n\n'
           '1. Straight after booking (text + email)\n"You\'re booked for [day, time] with [closer]. Here\'s what we\'ll cover, and a 2-minute video from someone like you who did it."\n\n'
           '2. Next morning (email)\n"Before our call: the 3 questions most people in your spot ask, answered."\n\n'
           '3. Day before (text)\n"Looking forward to tomorrow at [time]. Anything you want us to look at first?"\n\n'
           '4. One hour before (text)\n"See you at [time]. Here\'s the link: [link]."\n\n'
           '5. If they don\'t show (text, within 10 minutes)\n"No problem, things come up. Here are two new times: [A] or [B]?"')
    body = f"""{EXTRA}
<section class="band"><div class="wrap">
<h2>Today on the <em>board</em></h2><p class="mute">Sample data, so you can see how it works. Tap a lead to see the notes the closer gets.</p>
<div class="kpis"><div class="card"><b id="k-speed">-</b><span class="mute">average time to first call</span></div><div class="card"><b id="k-book">-</b><span class="mute">calls booked</span></div>
<div class="card"><b id="k-show">-</b><span class="mute">show rate this week</span></div><div class="card"><b id="k-due">-</b><span class="mute">follow-ups due today</span></div></div>
<div class="grid2"><div class="card" style="padding:8px 12px;overflow-x:auto"><table class="tbl"><thead><tr><th>Lead</th><th>Waiting</th><th class="hide">Owner</th><th>Status</th><th></th></tr></thead><tbody id="leads"></tbody></table></div>
<div class="card"><h3 id="n-name">Notes for the closer</h3><p class="mute" id="n-meta"></p><p id="n-body"></p></div></div>
</div></section>
<section class="band alt"><div class="wrap"><h2>The four <em>rules</em> under the board</h2><div class="cards">
<div class="card"><span class="num">1</span><h3>One owner, one timer</h3><p class="mute" style="margin:0">Every lead has a name on it from minute one.</p></div>
<div class="card"><span class="num">2</span><h3>Booked isn\u2019t shown</h3><p class="mute" style="margin:0">Count shows, not bookings.</p></div>
<div class="card"><span class="num">3</span><h3>Always a next step</h3><p class="mute" style="margin:0">A date on every lead until it\u2019s a yes or a clear no.</p></div>
<div class="card"><span class="num">4</span><h3>The closer starts warm</h3><p class="mute" style="margin:0">Setter notes sit where the closer looks first.</p></div></div></div></section>
<section class="band"><div class="wrap grid2"><div><h2>What took our show-up rate from <em>40%</em> to 85%</h2><p class="mute">Not just reminders. Every message from the yes to the call adds value, so they turn up sure they\u2019re in the right place.</p>
<div class="rule" style="margin-top:16px">{ICON['flag']}<span>A reminder says "don\u2019t forget". A good message says "this will be worth it".</span></div></div>{code('seq', 'Copy the sequence', seq)}</div></section>"""
    script = """
{const $=i=>document.getElementById(i),now=Date.now(),m=60000;
const L=[['Sam, consultancy','set',2,'New','Wants 5 more clients a month. Tried ads, burned budget. Decision maker. Budget agreed in principle.'],
['Priya, coaching','set',38,'Calling','Came from a webinar. Worried about time, not money. Partner joins the call.'],
['Tom, agency','set',300,'No answer x2','Asked about price on the form. Chase at 4pm with a short voice note.'],
['Lena, coaching','close',1440,'Booked Thu 10:00','Booked after one call. Has a team of 3. Main goal: stop doing sales herself.'],
['Ravi, consultancy','close',2880,'Showed, follow up','Liked it. Needs sign-off from co-founder. Send case study and book 15 minutes.']];
let sel=0,called={};
function age(x){return x<60?x+'m':x<1440?Math.round(x/60)+'h':Math.round(x/1440)+'d'}
function draw(){$('leads').innerHTML=L.map(([n,o,a,s],i)=>{const w=called[i]?0:a;const c=w<15?'':w<120?'hot':'cold';
return `<tr class="${i===sel?'sel':''}" data-i="${i}"><td>${n}</td><td><span class="age ${c}">${called[i]?'done':age(w)}</span></td><td class="hide">${o==='set'?'Setter':'Closer'}</td><td>${called[i]?'Called':s}</td><td>${called[i]?'':'<button class="mini" data-c="'+i+'">Called</button>'}</td></tr>`}).join('');
const l=L[sel];$('n-name').textContent=l[0];$('n-meta').textContent=(l[1]==='set'?'With the setter':'With the closer')+' \\u00b7 '+(called[sel]?'Called':l[3]);$('n-body').textContent=l[4];
const open=L.map((l,i)=>i).filter(i=>L[i][1]==='set'&&!called[i]);$('k-speed').textContent=open.length?age(Math.round(open.reduce((a,i)=>a+L[i][2],0)/open.length)):'0m';
$('k-book').textContent='6';$('k-show').textContent='5 of 6';$('k-due').textContent=String(L.filter((l,i)=>/No answer|follow/.test(l[3])&&!called[i]).length)}
$('leads').addEventListener('click',e=>{const c=e.target.closest('[data-c]');if(c){called[+c.dataset.c]=true;draw();return}const r=e.target.closest('tr[data-i]');if(r){sel=+r.dataset.i;draw()}});draw();}"""
    return page(b, title='The setter board', search=SEARCH['SETTER'], kw='SETTER', h1='The <em>setter</em> board',
                sub='Speed to lead, shows and follow-ups in one view. Plus the messages that got people to turn up.', picture=svg_setter(), body=body, script=script)


PAGES = {'LEAK': leak, 'CALLS': calls, 'WRAPPED': wrapped, 'HANDOFF': handoff, 'SETTER': setter}


def build(kw, workspace):
    return PAGES[kw](Brand(workspace))
