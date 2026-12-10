import os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
from shell import page, code, checklist, ICON as I

OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/user/lm/out'
os.makedirs(OUT, exist_ok=True)
pages = {}

# ------------------------------------------------------------------ shared: the WhatsApp brief builder
BRIEF_FIELDS = [
  ('b-name', 'Business name', 'text', 'Harbour Plumbing'),
  ('b-owner', 'Who it hands over to', 'text', 'Sam'),
  ('b-what', 'What you do', 'area', 'Plumbing repairs, boiler servicing and bathroom fits for homes.'),
  ('b-prices', 'Prices you are happy to share', 'area', 'Call-out: £75 (first hour)\nBoiler service: £90\nBathroom fits: quote after a visit'),
  ('b-hours', 'Opening hours', 'text', 'Mon to Fri 8am to 6pm, Sat 9am to 1pm'),
  ('b-area', 'Area you cover', 'text', 'Hastings, Bexhill and 10 miles around'),
  ('b-never', 'It never...', 'area', 'Gives discounts\nPromises a date or time\nGuesses a price that is not above'),
  ('b-hand', 'Hand over to you when...', 'area', 'Someone wants to book\nSomeone is unhappy or has a complaint\nAnything about money owed\nIt does not know the answer'),
  ('b-back', 'When you get back to people', 'text', 'within working hours'),
]
BRIEF_TPL = """You answer WhatsApp messages for {b-name}. You only talk about {b-name}. If someone asks about anything else, say politely that you can only help with questions about {b-name}.

WHAT WE DO
{b-what}

PRICES YOU CAN SHARE
{b-prices}

HOURS AND AREA
Open: {b-hours}
We cover: {b-area}

YOU NEVER
{b-never}

HAND OVER TO {b-owner}
When:
{b-hand}
Then say: "Thanks, I've passed this to {b-owner}, who'll get back to you {b-back}." Flag the chat for {b-owner} and stop replying in it.

STYLE
Short, friendly, plain English. One question at a time. Never make up a price, a date or an answer. If you're not sure, hand over."""


def brief_builder():
    f = []
    for i, lab, kind, val in BRIEF_FIELDS:
        inp = f'<textarea id="{i}" rows="3">{val}</textarea>' if kind == 'area' else f'<input type="text" id="{i}" value="{val}">'
        f.append(f'<div class="fld"><label class="f" for="{i}">{lab}</label>{inp}</div>')
    return f"""<div class="grid2"><div class="card"><p class="tag" style="margin-bottom:14px">Example filled in. Type over it.</p>{''.join(f)}</div>
<div style="position:sticky;top:16px">{code('brief-out', 'Your bot brief', '')}<p class="mute" style="margin-top:10px">Paste this in as the bot's instructions. Change it any time.</p></div></div>"""


BRIEF_JS = """
{
  const T = %s, ids = %s, line = s => s.split('\\n').map(x => x.trim()).filter(Boolean).map(x => x.startsWith('- ') ? x : '- ' + x).join('\\n');
  const multi = new Set(['b-prices','b-never','b-hand']);
  const draw = () => { let t = T; for (const i of ids) { const v = (document.getElementById(i).value || '').trim(); t = t.split('{' + i + '}').join(multi.has(i) ? line(v) : v); } document.getElementById('brief-out').textContent = t; };
  ids.forEach(i => document.getElementById(i).addEventListener('input', draw)); draw();
}
""" % (json.dumps(BRIEF_TPL), json.dumps([f[0] for f in BRIEF_FIELDS]))

PHONE = """<svg viewBox="0 0 360 330" role="img" aria-label="A customer messages at 23:04, the bot answers, and a booking is flagged to the owner" style="width:100%;height:auto;display:block">
<rect x="0" y="0" width="360" height="330" rx="18" fill="var(--soft)"/>
<text x="20" y="34" font-family="IBM Plex Mono" font-weight="600" font-size="15" fill="var(--cob)">23:04</text>
<text x="340" y="34" text-anchor="end" font-family="IBM Plex Sans" font-size="14" fill="var(--mute)">WhatsApp Business</text>
<rect x="20" y="52" width="250" height="62" rx="14" fill="var(--card)" stroke="var(--line)"/>
<text x="36" y="78" font-family="IBM Plex Sans" font-size="15" fill="var(--ink)">Hi, are you free Saturday</text>
<text x="36" y="99" font-family="IBM Plex Sans" font-size="15" fill="var(--ink)">to quote for a new boiler?</text>
<rect x="76" y="128" width="264" height="84" rx="14" fill="#2B3CF1"/>
<text x="92" y="154" font-family="IBM Plex Sans" font-size="15" fill="#fff">Hi! Yes, we cover your area and</text>
<text x="92" y="175" font-family="IBM Plex Sans" font-size="15" fill="#fff">Saturday mornings. What's the</text>
<text x="92" y="196" font-family="IBM Plex Sans" font-size="15" fill="#fff">postcode and the boiler's age?</text>
<text x="340" y="230" text-anchor="end" font-family="IBM Plex Mono" font-size="13" fill="var(--mute)">bot · 23:09</text>
<rect x="20" y="250" width="320" height="56" rx="14" fill="var(--strip)"/>
<circle cx="48" cy="278" r="13" fill="#2B3CF1"/><path d="M42 278l4 4 8-8" stroke="#fff" stroke-width="2.4" fill="none" stroke-linecap="round"/>
<text x="72" y="274" font-family="IBM Plex Sans" font-weight="600" font-size="15" fill="#F3F0E9">Booking flagged to you</text>
<text x="72" y="294" font-family="IBM Plex Sans" font-size="13" fill="#b3b0a6">You reply at 9am, already explained</text>
</svg>"""

TEST_CARDS = f"""<div class="cards">
<div class="card"><div class="ico">{I['chat']}</div><h3>1. An easy question</h3><p class="mute">"What are your hours?" It should answer straight from the brief.</p></div>
<div class="card"><div class="ico">{I['flag']}</div><h3>2. A booking</h3><p class="mute">"Can you come Saturday?" It should hand over to you, not promise a time.</p></div>
<div class="card"><div class="ico">{I['shield']}</div><h3>3. Off topic</h3><p class="mute">"Write me a poem." It should say it only helps with your business.</p></div>
</div>"""

# ------------------------------------------------------------------ REPLY
pages['reply'] = page(
  title='The WhatsApp bot brief', kw='REPLY',
  search='A free giveaway page with the brief AB Systems gives Grok to answer a WhatsApp Business line. Fill in your business details and copy a ready bot brief, then run three test messages. Ivory and cobalt build sheet with a phone chat picture.',
  h1='The brief we give Grok to answer WhatsApp',
  sub='Four parts: what you do, your hours and area, what it never says, and when it hands over to you. Fill yours in and copy it.',
  picture=PHONE,
  body=f"""
<section class="band"><div class="wrap"><h2>The four parts</h2><div class="cards">
<div class="card"><span class="num">1</span><h3>What you do + prices</h3><p class="mute">Only the prices you're happy to say out loud.</p></div>
<div class="card"><span class="num">2</span><h3>Hours + area</h3><p class="mute">So it can say yes or no in one line.</p></div>
<div class="card"><span class="num">3</span><h3>What it never says</h3><p class="mute">Discounts, dates, promises, guesses.</p></div>
<div class="card"><span class="num">4</span><h3>When it hands over</h3><p class="mute">Bookings, complaints, money. You step in.</p></div>
</div></div></section>
<section class="band alt"><div class="wrap"><h2>Build your brief</h2>{brief_builder()}</div></section>
<section class="band"><div class="wrap"><div class="rule">{I['shield']}<span>Keep it to your business only. Tell it what it can't answer, and to hand those to you.</span></div>
<h2 style="margin-top:36px">Test it from a second phone</h2>{TEST_CARDS}</div></section>""",
  script=BRIEF_JS)

# ------------------------------------------------------------------ WHATSAPP (long form)
ROUTE = """<svg viewBox="0 0 400 300" role="img" aria-label="Four steps: a business number, the profile, connect Grok, the brief, then a live test" style="width:100%;height:auto;display:block">
<path d="M50 70 H350 V150 H50 V230 H300" fill="none" stroke="var(--line)" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M50 70 H350 V150 H50 V230 H300" fill="none" stroke="#2B3CF1" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="2 12"/>
<g font-family="IBM Plex Sans" font-size="15">
<circle cx="50" cy="70" r="22" fill="#2B3CF1"/><text x="50" y="76" text-anchor="middle" fill="#fff" font-weight="600">1</text><text x="50" y="114" text-anchor="middle" fill="var(--ink)" font-weight="600">Number</text>
<circle cx="350" cy="70" r="22" fill="#2B3CF1"/><text x="350" y="76" text-anchor="middle" fill="#fff" font-weight="600">2</text><text x="290" y="36" text-anchor="middle" fill="var(--ink)" font-weight="600">Profile</text>
<circle cx="350" cy="150" r="22" fill="#2B3CF1"/><text x="350" y="156" text-anchor="middle" fill="#fff" font-weight="600">3</text><text x="250" y="190" text-anchor="middle" fill="var(--ink)" font-weight="600">Connect Grok</text>
<circle cx="50" cy="150" r="22" fill="#2B3CF1"/><text x="50" y="156" text-anchor="middle" fill="#fff" font-weight="600">4</text><text x="112" y="125" text-anchor="middle" fill="var(--ink)" font-weight="600">The brief</text>
<rect x="250" y="208" width="120" height="44" rx="22" fill="var(--strip)"/><text x="310" y="235" text-anchor="middle" fill="#F3F0E9" font-weight="600">Live test</text>
<text x="200" y="285" text-anchor="middle" fill="var(--mute)" font-size="14">You only step in when it matters</text>
</g></svg>"""

pages['whatsapp'] = page(
  title='WhatsApp that answers itself', kw='WHATSAPP',
  search='A free giveaway page: the full setup checklist for a WhatsApp Business line that Grok answers, plus a fill-in bot brief to copy and a three-message test plan. Ivory and cobalt route map of four steps with tick boxes that remember progress.',
  h1='WhatsApp Business that answers itself',
  sub='The full checklist from the video, plus the exact brief we give Grok. Tick as you go: this page remembers where you got to.',
  picture=ROUTE,
  body=f"""
<section class="band"><div class="wrap grid2"><div><h2>The checklist</h2>
{checklist('wa', [
 ('1. A number that belongs to the business', [
   ('n1', 'Get a virtual number', 'We used yourbusinessnumber.com: £6.99 a month + VAT when we signed up.'),
   ('n2', 'Install WhatsApp Business', 'Free. It runs next to your normal WhatsApp, so no second phone.'),
   ('n3', 'Register with the new number', 'Choose "Call me" for the code if texts don\'t reach it.'),
 ]),
 ('2. The profile', [
   ('p1', 'Business name, logo and category', ''),
   ('p2', 'Opening hours and the area you cover', ''),
   ('p3', 'Quick replies for the 3 to 5 questions you get every day', 'Prices, hours, area, how to book.'),
   ('p4', 'Away message', 'Most people stop here. Keep going.'),
 ]),
 ('3. Connect Grok', [
   ('g1', 'Open WhatsApp Web on Grok\'s own computer', ''),
   ('g2', 'Scan the QR code with the business phone', 'That one scan is the whole connection.'),
   ('g3', 'Set how often it checks for new messages', ''),
 ]),
 ('4. The brief', [
   ('b1', 'Fill in the brief builder below and paste it in', ''),
   ('b2', 'Run the three test messages', ''),
   ('b3', 'Decide when you check the flagged chats', 'Morning and end of day works for most.'),
 ]),
])}</div>
<div class="card" style="position:sticky;top:16px"><div class="ico">{I['flag']}</div><h3>How the hand-off works</h3><p>Easy questions get answered on its next check. Bookings, complaints and anything it isn't sure of come to you, already explained.</p><p class="mute" style="margin:0">You stop being the first reply, and stay the one who closes.</p></div>
</div></section>
<section class="band alt"><div class="wrap"><h2>The Grok brief</h2>{brief_builder()}</div></section>
<section class="band"><div class="wrap"><h2>The live test</h2>{TEST_CARDS}
<div class="rule" style="margin-top:28px">{I['shield']}<span>Keep it to your business only. Tell it what it can't answer, and to hand those to you.</span></div></div></section>""",
  script=BRIEF_JS, cta_title="Rather we set it up for you?")

# ------------------------------------------------------------------ NUMBER
TWO_PHONES = """<svg viewBox="0 0 400 300" role="img" aria-label="Before: one WhatsApp with family, suppliers and customers mixed. After: personal and business on separate lines" style="width:100%;height:auto;display:block">
<g font-family="IBM Plex Sans" font-size="14">
<text x="95" y="22" text-anchor="middle" fill="var(--mute)" font-weight="600">Before</text>
<rect x="20" y="34" width="150" height="250" rx="22" fill="var(--card)" stroke="var(--line)" stroke-width="2"/>
<g><rect x="34" y="56" width="122" height="34" rx="9" fill="var(--soft)"/><text x="46" y="78" fill="var(--ink)">Mum</text>
<rect x="34" y="98" width="122" height="34" rx="9" fill="var(--soft)"/><text x="46" y="120" fill="var(--ink)">Customer</text>
<rect x="34" y="140" width="122" height="34" rx="9" fill="var(--soft)"/><text x="46" y="162" fill="var(--ink)">Football group</text>
<rect x="34" y="182" width="122" height="34" rx="9" fill="var(--soft)"/><text x="46" y="204" fill="var(--ink)">Supplier</text>
<rect x="34" y="224" width="122" height="34" rx="9" fill="var(--soft)"/><text x="46" y="246" fill="var(--ink)">Customer</text></g>
<path d="M186 160h30" stroke="#2B3CF1" stroke-width="3" stroke-linecap="round"/><path d="M210 152l8 8-8 8" fill="none" stroke="#2B3CF1" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
<text x="305" y="22" text-anchor="middle" fill="var(--cob)" font-weight="600">After</text>
<rect x="232" y="34" width="150" height="112" rx="18" fill="var(--card)" stroke="var(--line)" stroke-width="2"/>
<text x="248" y="60" fill="var(--mute)" font-size="13">Personal</text>
<rect x="246" y="70" width="122" height="28" rx="8" fill="var(--soft)"/><text x="256" y="89" fill="var(--ink)">Mum</text>
<rect x="246" y="104" width="122" height="28" rx="8" fill="var(--soft)"/><text x="256" y="123" fill="var(--ink)">Football group</text>
<rect x="232" y="160" width="150" height="124" rx="18" fill="#2B3CF1"/>
<text x="248" y="186" fill="#fff" font-size="13" font-weight="600">Business line</text>
<rect x="246" y="196" width="122" height="28" rx="8" fill="#ffffff2e"/><text x="256" y="215" fill="#fff">Customer</text>
<rect x="246" y="230" width="122" height="28" rx="8" fill="#ffffff2e"/><text x="256" y="249" fill="#fff">Supplier</text>
<text x="307" y="276" text-anchor="middle" fill="#fff" font-size="12">hours · quick replies · team</text>
</g></svg>"""

pages['number'] = page(
  title='WhatsApp number checklist', kw='NUMBER',
  search='A free giveaway checklist for setting up a cheap WhatsApp Business number without a second phone: virtual number, verification, profile, quick replies and away message. Tick boxes remember progress; a before and after picture of a mixed inbox.',
  h1='Your WhatsApp Business setup checklist',
  sub="Give the business its own line, on the phone you already have. About 15 minutes. Tick as you go: this page remembers.",
  picture=TWO_PHONES,
  body=f"""
<section class="band"><div class="wrap grid2"><div><h2>Set it up</h2>
{checklist('num', [
 ('The number', [
   ('a1', 'Get a virtual number', 'We used yourbusinessnumber.com: £6.99 a month + VAT when we signed up.'),
   ('a2', 'Install WhatsApp Business', 'Free from the App Store or Google Play. It sits next to your normal WhatsApp.'),
   ('a3', 'Register with the new number', 'Pick "Call me" for the code, then type it in.'),
 ]),
 ('The profile', [
   ('b1', 'Business name and logo', 'Use the name customers know you by.'),
   ('b2', 'Category and a one-line description', 'What you do and where. Keep it plain.'),
   ('b3', 'Opening hours', ''),
   ('b4', 'Area you cover or your address', ''),
   ('b5', 'Website or booking link', ''),
 ]),
 ('Business tools', [
   ('c1', 'Greeting message', 'For the first message someone sends you.'),
   ('c2', 'Away message', 'For outside your hours. Say when you\'ll reply.'),
   ('c3', 'Quick replies', 'Save 3 to 5 answers you type every day. Examples on the right.'),
 ]),
])}</div>
<div><h2>Quick replies to steal</h2>
{code('qr', '/prices', 'Our call-out is £__ for the first hour, then £__ per hour after that. Bigger jobs, we quote after a quick look.')}
<div style="height:12px"></div>{code('qr2', '/hours', "We're open Mon to Fri, 8am to 6pm, and Saturday mornings. Message any time and we'll reply in working hours.")}
<div style="height:12px"></div>{code('qr3', '/book', "Happy to book you in. What's your postcode, and which day suits you best this week?")}
<p class="mute" style="margin-top:10px">Type / in a chat and the reply drops in. Fill the blanks with your own prices.</p></div>
</div></section>
<section class="band alt"><div class="wrap grid2">
<div class="card"><div class="ico">{I['user']}</div><h3>Now you can hand it over</h3><p class="mute" style="margin:0">A business line can be answered by someone on your team. Your personal number can't.</p></div>
<div class="card"><div class="ico">{I['bolt']}</div><h3>Next: make it reply on its own</h3><p class="mute" style="margin:0">Comment <b>REPLY</b> on our WhatsApp bot video and we'll send you the brief we give Grok.</p></div>
</div></section>""")

# ------------------------------------------------------------------ FAST
TRADES = {
 'Any business': "Hi {name}, thanks for getting in touch. Yes, we can help with that. {q} I can {slot}. Does that work for you?|What's the main thing you need sorted?",
 'Plumbers': "Hi {name}, thanks for getting in touch. Yes, we can help with that. {q} I can come out {slot}. Does that work?|Is water leaking right now, or can it wait a day?",
 'Electricians': "Hi {name}, thanks for the message. Yes, that's something we do. {q} I can pop round {slot} to take a look. Does that suit you?|Is anything not working at all right now, or is it a new job?",
 'Roofers': "Hi {name}, thanks for getting in touch. Yes, we can quote for that. {q} I can come and look {slot}. Does that work?|Is it letting water in at the moment?",
 'Builders': "Hi {name}, thanks for getting in touch. Yes, that's the kind of job we do. {q} I can come and look {slot}. Does that work?|When are you hoping to start?",
 'Estate agents': "Hi {name}, thanks for your interest. Yes, it's still available. {q} I can show you round {slot}. Does that work?|Are you buying or renting, and is there anything to sell first?",
 'Wedding venues': "Hi {name}, congratulations, and thanks for asking about us. {q} I can show you round {slot}, or give you a call then. Which suits you?|Do you have a date in mind, and roughly how many guests?",
 'Solicitors': "Hi {name}, thanks for contacting us. Yes, this is an area we help with. {q} I can book you a short call {slot}. Does that work?|Is there a deadline we should know about?",
 'Auction houses': "Hi {name}, thanks for sending this. We'd be happy to take a look. {q} I can give you a first view {slot}.|Could you send a few photos, including any marks or signatures?",
}
CLOCK = """<svg viewBox="0 0 400 250" role="img" aria-label="An enquiry at 8am. A reply at 8:15 starts the conversation. A reply at 6pm is often too late" style="width:100%;height:auto;display:block">
<g font-family="IBM Plex Sans" font-size="14">
<rect x="20" y="100" width="360" height="16" rx="8" fill="var(--line)"/>
<rect x="20" y="100" width="22" height="16" rx="8" fill="#2B3CF1"/>
<circle cx="24" cy="108" r="11" fill="var(--strip)"/><text x="24" y="80" text-anchor="middle" fill="var(--ink)" font-weight="600">8:00</text>
<text x="24" y="60" text-anchor="middle" fill="var(--mute)" font-size="13">Enquiry</text>
<path d="M42 118 V160" stroke="#2B3CF1" stroke-width="2.5"/><rect x="20" y="160" width="160" height="62" rx="14" fill="#2B3CF1"/>
<text x="36" y="186" fill="#fff" font-weight="600">8:15 you reply</text><text x="36" y="206" fill="#fff" font-size="13">The chat starts with you</text>
<circle cx="372" cy="108" r="11" fill="var(--mute)"/><text x="372" y="80" text-anchor="end" fill="var(--mute)" font-weight="600">18:00</text>
<path d="M372 118 V160" stroke="var(--mute)" stroke-width="2.5" stroke-dasharray="4 5"/><rect x="226" y="160" width="160" height="62" rx="14" fill="var(--card)" stroke="var(--line)"/>
<text x="242" y="186" fill="var(--mute)" font-weight="600">6pm you reply</text><text x="242" y="206" fill="var(--mute)" font-size="13">Often already gone</text>
<text x="200" y="30" text-anchor="middle" fill="var(--cob)" font-family="IBM Plex Mono" font-weight="600" font-size="16">The 15-minute rule</text>
</g></svg>"""

pages['fast'] = page(
  title='The instant-reply template', kw='FAST',
  search='A free giveaway page with the 15-minute rule and an instant-reply template for enquiries, versioned for plumbers, electricians, roofers, builders, estate agents, wedding venues, solicitors and auction houses. Pick your trade, fill in your free slot and copy the message.',
  h1='The instant-reply template',
  sub="People often message a few firms at once. The first useful reply tends to start the conversation. Here's ours.",
  picture=CLOCK,
  body=f"""
<section class="band"><div class="wrap"><h2>Answer. One question. Offer a time.</h2><div class="cards">
<div class="card"><span class="num">1</span><h3>Answer</h3><p class="mute">Yes, we do that. Show you read it.</p></div>
<div class="card"><span class="num">2</span><h3>One useful question</h3><p class="mute">The one that tells you how urgent or how big.</p></div>
<div class="card"><span class="num">3</span><h3>Offer a time</h3><p class="mute">A real slot. Not "let me know when suits".</p></div>
</div></div></section>
<section class="band alt"><div class="wrap"><h2>Pick your trade</h2>
<div class="chips" role="group" aria-label="Trade">{''.join(f'<button class="chip" aria-pressed="{str(i == 0).lower()}" data-t="{t}">{t}</button>' for i, t in enumerate(TRADES))}</div>
<div class="grid2"><div class="card">
<div class="fld"><label class="f" for="f-name">Their name</label><input type="text" id="f-name" value="Jo"></div>
<div class="fld"><label class="f" for="f-slot">Your first free slot</label><input type="text" id="f-slot" value="tomorrow at 10am"></div>
<div class="fld"><label class="f" for="f-q">Your one question</label><textarea id="f-q" rows="2"></textarea></div>
<p class="mute" style="margin:0">Save it as a quick reply, or as the auto-reply on your enquiry form, so it goes out in seconds.</p></div>
<div>{code('fast-out', 'Your reply', '')}</div></div></div></section>
<section class="band"><div class="wrap grid2">
<div class="card"><div class="ico">{I['clock']}</div><h3>No system yet? Start here</h3><p class="mute" style="margin:0">Phone notifications on for enquiries only. Reply within 15 minutes in working hours with the template. That's it.</p></div>
<div class="card"><div class="ico">{I['bolt']}</div><h3>What we build for clients</h3><p class="mute" style="margin:0">Every enquiry lands on one board, gets an instant reply, and the right person gets pinged.</p></div>
</div></section>""",
  script="""
{
  const T = %s; let cur = Object.keys(T)[0];
  const q = document.getElementById('f-q'), out = document.getElementById('fast-out');
  const draw = () => { const [tpl] = T[cur].split('|'); const v = id => document.getElementById(id).value.trim();
    out.textContent = tpl.replace('{name}', v('f-name') || 'there').replace('{slot}', v('f-slot') || 'tomorrow at 10am').replace('{q}', q.value.trim()); };
  const pick = t => { cur = t; q.value = T[t].split('|')[1]; document.querySelectorAll('.chip[data-t]').forEach(c => c.setAttribute('aria-pressed', String(c.dataset.t === t))); draw(); };
  document.querySelectorAll('.chip[data-t]').forEach(c => c.addEventListener('click', () => pick(c.dataset.t)));
  ['f-name','f-slot','f-q'].forEach(i => document.getElementById(i).addEventListener('input', draw));
  pick(cur);
}
""" % json.dumps(TRADES))

# ------------------------------------------------------------------ STAFF
BOTS = [('Outreach', 'Finds and writes to new leads'), ('Inbox', 'Sorts email and drafts replies'), ('Content', 'Turns ideas into posts and scripts'), ('Admin', 'Invoices, follow-ups and reminders')]
ORG = """<svg viewBox="0 0 420 300" role="img" aria-label="Chief of staff at the top, handing work to four bots, each with one job" style="width:100%%;height:auto;display:block">
<g font-family="IBM Plex Sans">
<rect x="110" y="16" width="200" height="74" rx="16" fill="#2B3CF1"/>
<text x="210" y="48" text-anchor="middle" fill="#fff" font-weight="600" font-size="18">Chief of staff</text>
<text x="210" y="70" text-anchor="middle" fill="#dfe2ff" font-size="13">plans the day · hands out jobs</text>
<path d="M210 90 V122 M56 122 H364 M56 122 V150 M159 122 V150 M261 122 V150 M364 122 V150" stroke="var(--ink)" stroke-width="2.5" fill="none" stroke-linecap="round"/>
%s
<rect x="110" y="246" width="200" height="40" rx="20" fill="var(--strip)"/><text x="210" y="271" text-anchor="middle" fill="#F3F0E9" font-weight="600" font-size="14">You brief one chat, not five</text>
</g></svg>""" % ''.join(
  f'<rect x="{x-48}" y="150" width="96" height="78" rx="14" fill="var(--card)" stroke="var(--line)" stroke-width="2"/>'
  f'<text x="{x}" y="180" text-anchor="middle" fill="var(--ink)" font-weight="600" font-size="15">{n}</text>'
  f'<text x="{x}" y="204" text-anchor="middle" fill="var(--mute)" font-size="12">one job</text>'
  for x, (n, _) in zip([56, 159, 261, 364], BOTS))

STAFF_TPL = """You are my chief of staff for {biz}. You don't do the work yourself. You plan it and hand it to the right bot.

YOUR TEAM
{team}

EVERY MORNING
I'll tell you what matters today. Then:
1. Turn it into today's plan: no more than 5 priorities, in order.
2. Give each priority to the one bot whose job fits. If none fits, it's mine.
3. Write each bot a short brief I can paste straight in: the goal, what "done" looks like, the facts it needs, and when it's due.
4. List what only I can do. Keep it short.

END OF THE DAY
When I paste back what the bots did, tell me what's done, what's stuck, and what moves to tomorrow.

RULES
- Never give a bot a job outside its role. If a task fits no one, flag it.
- If something is unclear, ask me one question. Don't guess.
- Short, plain English. No waffle."""
BOT_TPL = """You are {name}, part of my AI team at {biz}. You have one job: {job}.

You get briefs from my chief of staff. For each brief:
- Do only what's in the brief, and only work that fits your job.
- If the brief is missing something you need, ask one question.
- Finish with: what you did, what's left, and anything I need to check."""

pages['staff'] = page(
  title='The chief of staff prompt', kw='STAFF',
  search='A free giveaway page with an AI chief of staff prompt that plans the day and hands jobs to a small team of AI bots, each with one job. Name your bots, copy the chief prompt and a one-job prompt for each bot. Org chart picture in ivory and cobalt.',
  h1='Your AI chief of staff, and the bots under it',
  sub='One bot plans the day and hands out the work. Every other bot has one job. You brief one chat, not five.',
  picture=ORG,
  body=f"""
<section class="band"><div class="wrap"><h2>How a day runs</h2><div class="cards">
<div class="card"><span class="num">1</span><h3>Morning</h3><p class="mute">Tell the chief what matters today.</p></div>
<div class="card"><span class="num">2</span><h3>The plan</h3><p class="mute">It ranks the priorities and writes each bot its brief.</p></div>
<div class="card"><span class="num">3</span><h3>The work</h3><p class="mute">Paste each brief into its bot. One job each.</p></div>
<div class="card"><span class="num">4</span><h3>Evening</h3><p class="mute">Paste the results back. Done, stuck, tomorrow.</p></div>
</div></div></section>
<section class="band alt"><div class="wrap"><h2>Build your team</h2>
<div class="grid2"><div class="card"><p class="tag" style="margin-bottom:14px">Our example team. Rename them to yours.</p>
<div class="fld"><label class="f" for="s-biz">Your business</label><input type="text" id="s-biz" value="my business"></div>
{''.join(f'<div class="fld" style="display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.6fr);gap:8px"><input type="text" id="s-n{i}" aria-label="Bot {i+1} name" value="{n}"><input type="text" id="s-j{i}" aria-label="Bot {i+1} job" value="{j}"></div>' for i, (n, j) in enumerate(BOTS))}
<p class="mute" style="margin:0">Leave a row empty to drop that bot. Pin each bot as its own chat or project.</p></div>
<div>{code('staff-out', 'Chief of staff prompt', '')}</div></div></div></section>
<section class="band"><div class="wrap grid2">
<div>{code('bot-out', 'One-job prompt (first bot)', '')}<div class="chips" style="margin-top:12px" id="bot-pick" role="group" aria-label="Which bot"></div></div>
<div><div class="rule">{I['check']}<span>It only works if every bot has one job, and the chief knows exactly what each one does.</span></div>
<p class="mute" style="margin-top:16px">Works in any AI chat that lets you keep separate, pinned chats or projects: Claude, ChatGPT or Grok.</p></div>
</div></section>""",
  script="""
{
  const ST = %s, BT = %s, v = id => document.getElementById(id).value.trim();
  let pick = 0;
  const bots = () => [0,1,2,3].map(i => ({ i, name: v('s-n' + i), job: v('s-j' + i) })).filter(b => b.name);
  const draw = () => {
    const biz = v('s-biz') || 'my business', bs = bots();
    document.getElementById('staff-out').textContent = ST.replace('{biz}', biz).replace('{team}', bs.map(b => '- ' + b.name + ': ' + (b.job || 'one job, to fill in')).join('\\n') || '- (add your bots)');
    if (!bs.find(b => b.i === pick)) pick = bs.length ? bs[0].i : 0;
    const b = bs.find(x => x.i === pick) || { name: 'Bot', job: 'one job' };
    document.getElementById('bot-out').textContent = BT.replace('{name}', b.name).replace('{biz}', biz).replace('{job}', (b.job || 'one job').replace(/^./, c => c.toLowerCase()));
    document.querySelector('#bot-out').closest('.code').querySelector('.bar span').textContent = 'One-job prompt: ' + b.name;
    const bp = document.getElementById('bot-pick'); bp.innerHTML = '';
    bs.forEach(x => { const c = document.createElement('button'); c.className = 'chip'; c.textContent = x.name; c.setAttribute('aria-pressed', String(x.i === pick)); c.onclick = () => { pick = x.i; draw(); }; bp.appendChild(c); });
  };
  ['s-biz','s-n0','s-j0','s-n1','s-j1','s-n2','s-j2','s-n3','s-j3'].forEach(i => document.getElementById(i).addEventListener('input', draw));
  draw();
}
""" % (json.dumps(STAFF_TPL), json.dumps(BOT_TPL)))

# ------------------------------------------------------------------ DM
FLOW = """<svg viewBox="0 0 400 392" role="img" aria-label="Someone comments the word, gets a public reply, a DM asking for a tap, the link, then one question that starts a chat" style="width:100%%;height:auto;display:block">
<g font-family="IBM Plex Sans" font-size="15">
<path d="M40 40 V352" stroke="var(--line)" stroke-width="6" stroke-linecap="round"/>
%s
</g></svg>""" % ''.join(
  f'<circle cx="40" cy="{y}" r="17" fill="{c}"/><text x="40" y="{y+5}" text-anchor="middle" fill="#fff" font-weight="600">{n}</text>'
  f'<rect x="72" y="{y-22}" width="310" height="44" rx="12" fill="{bg}" stroke="var(--line)"/>'
  f'<text x="88" y="{y+5}" fill="{fg}" font-weight="600">{t}</text>'
  for n, y, t, c, bg, fg in [
    (1, 40, 'They comment the word', '#2B3CF1', 'var(--card)', 'var(--ink)'),
    (2, 102, 'Public reply: "Sent, check your DMs"', '#2B3CF1', 'var(--card)', 'var(--ink)'),
    (3, 164, 'DM: tap below  [ Send it ]', '#2B3CF1', 'var(--card)', 'var(--ink)'),
    (4, 226, 'Following? If not: follow, tap again', '#2B3CF1', 'var(--card)', 'var(--ink)'),
    (5, 288, 'DM: the free thing  [ Open ]', '#2B3CF1', 'var(--card)', 'var(--ink)'),
    (6, 350, 'One question. Now it\'s a chat.', '#191A19', '#2B3CF1', '#fff'),
  ])

pages['dm'] = page(
  title='The comment-to-DM flow map', kw='DM',
  search='A free giveaway page mapping the comment-keyword to DM flow on Instagram: comment, public reply, a DM asking for a tap, the link, then one question that starts a conversation. With a setup checklist and example questions. Ivory and cobalt step map.',
  h1='The comment-to-DM flow map',
  sub="You just went through it. Here's every step, why it's there, and how to set up your own.",
  picture=FLOW,
  body=f"""
<section class="band"><div class="wrap grid2">
<div class="card"><div class="ico">{I['q']}</div><h3>Why the tap?</h3><p class="mute" style="margin:0">Instagram lets a business send one message to someone who commented, until they reply. The tap is their reply, so the chat opens and the link can follow.</p></div>
<div class="card"><div class="ico">{I['chat']}</div><h3>Why follow first?</h3><p class="mute">The free thing goes to followers. Not following yet? One tap to follow, one tap to check again.</p><h3>Why the question?</h3><p class="mute" style="margin:0">They asked first, so this isn't a cold DM. One question at the end turns a download into a real conversation.</p></div>
</div></section>
<section class="band alt"><div class="wrap grid2"><div><h2>Set up your own</h2>
{checklist('dm', [
 ('Before you post', [
   ('k1', 'Pick one keyword per video', 'Short, easy to spell, and tied to the free thing.'),
   ('k2', 'Make the free thing', 'A checklist, template or map. Something they can use today.'),
   ('k3', 'Write the DM', 'One line, the link button, then one question.'),
   ('k4', 'Say the keyword in the video and the caption', ''),
 ]),
 ('Switch it on', [
   ('s1', 'Set the automation on that post', 'Comment word in, public reply, follow check, DM, link.'),
   ('s2', 'Test it from a second account', 'Comment the word and check every step lands.'),
   ('s3', 'Answer the replies yourself', 'That\'s where the conversations start.'),
 ]),
])}</div>
<div><h2>Questions that start a chat</h2>
{code('q1', 'Ask what they do', "Here you go. Quick one: what's your business?")}
<div style="height:12px"></div>{code('q2', 'Ask what made them comment', 'Enjoy it. What made you comment, is this something you\'re working on right now?')}
<div style="height:12px"></div>{code('q3', 'Ask where they are stuck', "There you go. What's the one part of this you'd want sorted first?")}
<p class="mute" style="margin-top:12px">We run ours on HellaChat, our own setup built on the open-source FewChat. ManyChat does the same job.</p></div>
</div></section>""")

# ------------------------------------------------------------------ AEO
DIALS = """<svg viewBox="0 0 400 290" role="img" aria-label="The audit scores your site on SEO, GEO and AEO, then gives a fix list as a Word doc and a PDF" style="width:100%%;height:auto;display:block">
<g font-family="IBM Plex Sans">
%s
<rect x="20" y="182" width="360" height="92" rx="16" fill="var(--strip)"/>
<text x="40" y="214" fill="#F3F0E9" font-weight="600" font-size="16">Your fix list</text>
<rect x="40" y="228" width="120" height="8" rx="4" fill="#ffffff40"/><rect x="40" y="246" width="90" height="8" rx="4" fill="#ffffff40"/>
<rect x="232" y="206" width="62" height="50" rx="10" fill="#2B3CF1"/><text x="263" y="237" text-anchor="middle" fill="#fff" font-weight="600" font-size="14">Word</text>
<rect x="302" y="206" width="62" height="50" rx="10" fill="#F3F0E9"/><text x="333" y="237" text-anchor="middle" fill="#191A19" font-weight="600" font-size="14">PDF</text>
</g></svg>""" % ''.join(
  f'<circle cx="{x}" cy="76" r="48" fill="none" stroke="var(--line)" stroke-width="12"/>'
  f'<circle cx="{x}" cy="76" r="48" fill="none" stroke="#2B3CF1" stroke-width="12" stroke-dasharray="{a} 400" transform="rotate(-90 {x} 76)" stroke-linecap="round"/>'
  f'<text x="{x}" y="84" text-anchor="middle" fill="var(--ink)" font-weight="700" font-size="22">{n}</text>'
  f'<text x="{x}" y="152" text-anchor="middle" fill="var(--mute)" font-size="13">{s}</text>'
  for x, a, n, s in [(70, 180, 'SEO', 'Google, Bing'), (200, 120, 'GEO', 'ChatGPT, Gemini'), (330, 80, 'AEO', 'Answers, voice')])

pages['aeo'] = page(
  title='The free AEO audit skill', kw='AEO',
  search='A free giveaway page for a Claude skill by SNLabat that audits a website for SEO, GEO and AEO and returns scores and a fix list as a Word doc and PDF. Check if AI names you, install the skill in five steps, and copy prompts to run it. Credit to the skill author.',
  h1='Get named when people ask AI',
  sub='A free Claude skill that audits your site for Google, AI search and answer engines, then gives you scores and a fix list.',
  picture=DIALS,
  body=f"""
<section class="band ink"><div class="wrap grid2" style="align-items:center">
<div><p style="font:600 15px/1 'IBM Plex Mono',monospace;color:#8d97ff;margin-bottom:10px">Credit where it's due</p><h2 style="color:#F3F0E9">Built by SNLabat, not us. We just use it.</h2><p class="mute" style="margin:0">Free and open on GitHub. Give the repo a star if it helps you.</p></div>
<div><a class="btn" href="https://github.com/SNLabat/SEO-GEO-AEO-Skill">Get the skill on GitHub</a><p class="mute" style="margin-top:10px;font-size:15px;overflow-wrap:anywhere">github.com/SNLabat/SEO-GEO-AEO-Skill</p></div>
</div></section>
<section class="band"><div class="wrap grid2"><div><h2>First: are you in the answer?</h2>
<div class="fld"><label class="f" for="a-what">What you do</label><input type="text" id="a-what" value="kitchen fitter"></div>
<div class="fld"><label class="f" for="a-where">Where</label><input type="text" id="a-where" value="Brighton"></div>
{code('a-ask', 'Ask ChatGPT, Grok or Gemini', '')}
<p class="mute" style="margin-top:10px">Count the firms it names. Are you one of them?</p></div>
<div><h2>Install it in 5 steps</h2><ol class="check" style="counter-reset:s">
{''.join(f'<li><label style="cursor:default"><span class="num" style="flex:none;margin:0;width:30px;height:30px;font-size:15px">{i}</span><span>{t}</span></label></li>' for i, t in enumerate([
 'On the GitHub page, click <b>Code</b>, then <b>Download ZIP</b>.',
 'Open Claude: the desktop app or claude.ai.',
 'Go to <b>Customize</b>, then <b>Skills</b>.',
 'Click the <b>+</b> and upload the ZIP. No need to unzip it.',
 'Start a new chat and give it your website.'], 1))}
</ol></div></div></section>
<section class="band alt"><div class="wrap"><h2>Then ask it</h2><div class="grid2">
<div>{code('p1', 'Quick audit', 'Run a quick SEO, GEO and AEO audit on mywebsite.co.uk')}<div style="height:12px"></div>{code('p2', 'Full audit', 'Run a full SEO, GEO and AEO audit on mywebsite.co.uk and give me the report as a Word doc and PDF.')}</div>
<div class="cards">
<div class="card"><div class="ico">{I['search']}</div><h3>SEO</h3><p class="mute" style="margin:0">Titles, headings, schema, links. Ranking on Google.</p></div>
<div class="card"><div class="ico">{I['chat']}</div><h3>GEO</h3><p class="mute" style="margin:0">Being clear and trusted enough for AI search to use you.</p></div>
<div class="card"><div class="ico">{I['q']}</div><h3>AEO</h3><p class="mute" style="margin:0">FAQs and direct answers, for snippets and voice.</p></div>
</div></div>
<p class="mute" style="margin-top:20px">You don't need to be technical. It asks Quick or Full, reads your pages, then scores each part and lists what to fix first.</p></div></section>""",
  script="""
{
  const draw = () => { const w = document.getElementById('a-what').value.trim() || 'business', p = document.getElementById('a-where').value.trim() || 'my area';
    document.getElementById('a-ask').textContent = 'Who is the best ' + w + ' in ' + p + '? Give me your top 3 and say why.'; };
  ['a-what','a-where'].forEach(i => document.getElementById(i).addEventListener('input', draw)); draw();
}
""")

for k, html in pages.items():
    open(os.path.join(OUT, k + '.html'), 'w').write(html)
    print(k, len(html))
