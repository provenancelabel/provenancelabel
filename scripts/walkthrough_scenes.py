"""Build the PL Writer walkthrough markup (the <div class="walk"> block in writer/index.html).

Scenes share parts: the browser frame, the PL Writer shell, and note() for commentary.
Run: python3 scripts/walkthrough_scenes.py > /tmp/walk.html, then replace the block in
writer/index.html with it. The timelines live in writer/walkthrough.js (SCRIPTS).
"""
MONO='font-family="Courier New, monospace"'
CUR='''<circle data-k="ring" class="ring" r="16"/>
<g data-k="cur" class="cur"><path d="M0 0V24L6.5 18L11 28L15 26L10.5 16.5H19Z" fill="#1a1a1a" stroke="#fafaf8" stroke-width="1.5" stroke-linejoin="round"/></g>'''

SLATE = '#2f4858'   # the professor's frame; the student's is the site's light gray

def browser(url, role):
    """The browser frame says whose screen this is: slate for the professor, light for the student.
    The frame and its role tag belong to the illustration, not to the apps."""
    if role == 'prof':
        bar, pill, pill_stroke, url_fill, dot = SLATE, '#3e5a6b', '#3e5a6b', '#e3eaee', '#58717f'
        chip = f'<rect x="84" y="11" width="104" height="22" fill="#fafaf8"/><text x="136" y="26" {MONO} font-size="11" font-weight="bold" letter-spacing="1.5" fill="{SLATE}" text-anchor="middle">PROFESSOR</text>'
    else:
        bar, pill, pill_stroke, url_fill, dot = '#f0ede8', '#fafaf8', '#d4cfc8', '#6b6560', '#d4cfc8'
        chip = f'<rect x="84.5" y="11.5" width="103" height="21" fill="none" stroke="#1a1a1a"/><text x="136" y="26" {MONO} font-size="11" font-weight="bold" letter-spacing="1.5" fill="#1a1a1a" text-anchor="middle">STUDENT</text>'
    return f'''<rect width="1200" height="750" fill="#fafaf8"/>
<rect width="1200" height="44" fill="{bar}"/>
<circle cx="24" cy="22" r="6" fill="{dot}"/><circle cx="44" cy="22" r="6" fill="{dot}"/><circle cx="64" cy="22" r="6" fill="{dot}"/>
{chip}
<rect x="200" y="11" width="800" height="22" rx="11" fill="{pill}" stroke="{pill_stroke}"/>
<text x="600" y="27" {MONO} font-size="13" fill="{url_fill}" text-anchor="middle">{url}</text>'''

def note(k, dot, tx, ty, lines):
    """Commentary: an overlay, not part of the app. Dot on the target, dashed leader, dark card."""
    dx, dy = dot
    body = f'<text class="note-text" x="{tx}" y="{ty}">{lines[0]}'
    for l in lines[1:]:
        body += f'<tspan x="{tx}" dy="25">{l}</tspan>'
    body += '</text>'
    return f'''<g data-k="{k}" class="note fade">
<line class="note-lead" x1="{dx}" y1="{dy}" x2="{tx+8}" y2="{ty-30}"/>
<circle class="note-dot" cx="{dx}" cy="{dy}" r="7"/>
<rect class="note-card"/><rect class="note-bar"/>
{body}
</g>'''

def writer(panel='', doc='', footer='', top=None):
    return browser('writer.provenancelabel.org/?assignment=k7Qm2x', 'student') + f'''
<line x1="0" y1="96" x2="1200" y2="96" stroke="#d4cfc8"/>
<text x="32" y="76" {MONO} font-size="14" font-weight="bold" letter-spacing="1.5" fill="#1a1a1a">PL WRITER</text>
{top or TOP}
<rect x="190" y="128" width="610" height="150" fill="#f0e6e0"/>
<rect x="190" y="128" width="4" height="150" fill="#c8481a"/>
<text x="216" y="160" {MONO} font-size="12" font-weight="bold" letter-spacing="1.5" fill="#c8481a">EDU 710 · FROM PROF. EXAMPLE</text>
<text x="216" y="194" font-size="20" fill="#1a1a1a">Essay 2: Memory and evidence</text>
<text x="216" y="224" font-size="15" fill="#6b6560">1,200–1,500 words. Use at least two quoted sources. You may</text>
<text x="216" y="246" font-size="15" fill="#6b6560">use AI to talk through ideas. Due Oct 20, 11:59 PM.</text>
<text x="190" y="334" font-size="32" fill="#1a1a1a">What the river remembers</text>
<g fill="#d4cfc8">
<rect x="190" y="366" width="600" height="11" rx="2"/><rect x="190" y="392" width="585" height="11" rx="2"/>
<rect x="190" y="418" width="598" height="11" rx="2"/><rect x="190" y="444" width="390" height="11" rx="2"/>
</g>
<line x1="840" y1="96" x2="840" y2="690" stroke="#d4cfc8"/>
<text x="864" y="130" {MONO} font-size="12" font-weight="bold" letter-spacing="1.5" fill="#c8481a">YOUR AI · CLAUDE</text>
{panel or IDLE}
{doc}
<rect x="0" y="690" width="1200" height="60" fill="#f0ede8"/>
<text x="32" y="726" {MONO} font-size="14" fill="#1a1a1a" xml:space="preserve">{footer}</text>'''

TOP = f'''<text x="1040" y="77" {MONO} font-size="13" fill="#6b6560" text-anchor="end">Saved · recording</text>
<rect x="1060" y="58" width="112" height="28" fill="#1a1a1a"/>
<text x="1116" y="77" {MONO} font-size="12" fill="#fafaf8" text-anchor="middle" letter-spacing="1">TURN IN</text>'''

IDLE = '''<g data-k="idle" class="fade on">
<text x="864" y="162" font-size="15" fill="#6b6560">Connected. Anything your AI</text>
<text x="864" y="184" font-size="15" fill="#6b6560">sends will appear here.</text>
</g>'''

L12 = '''<text x="190" y="498" font-size="19" fill="#1a1a1a">My grandmother kept the flood line penciled on the kitchen</text>
<text x="190" y="528" font-size="19" fill="#1a1a1a">doorframe, a record no one had asked her to keep.</text>'''
QUOTE_DONE = f'''<rect x="180" y="551" width="3" height="30" fill="#6b6560"/>
<text x="800" y="571" {MONO} font-size="11" letter-spacing="1.5" fill="#6b6560" text-anchor="end">QUOTED</text>
<text x="190" y="572" font-size="19" fill="#1a1a1a">“Memory is the treasury and guardian of all things.” — Cicero</text>'''

def svg(label, body, active=False):
    cls = 'walk-scene active' if active else 'walk-scene'
    hid = '' if active else ' aria-hidden="true"'
    return f'<svg class="{cls}" viewBox="0 0 1200 750" font-family="Georgia, serif" role="img"{hid} aria-label="{label}">\n{body}\n{CUR}\n</svg>'

# ── 1 · Assign
s1 = svg("A professor makes an assignment in the dashboard: a title, instructions and a due date. Creating it gives one link, which they copy to send to the class.",
browser('registry.provenancelabel.org/dashboard/classes', 'prof') + f'''
<text x="190" y="96" {MONO} font-size="13" fill="#c8481a">← EDU 710 · Research Writing</text>
<text x="190" y="140" {MONO} font-size="28" fill="#1a1a1a">New assignment</text>
<g {MONO} font-size="11" font-weight="bold" letter-spacing="1.5" fill="#6b6560">
<text x="190" y="186">TITLE</text><text x="190" y="268">INSTRUCTIONS</text><text x="190" y="380">DUE</text>
</g>
<rect x="190" y="196" width="820" height="42" fill="#ffffff" stroke="#d4cfc8"/>
<text data-k="title" x="206" y="223" font-size="17" fill="#1a1a1a"></text>
<rect x="190" y="278" width="820" height="76" fill="#ffffff" stroke="#d4cfc8"/>
<text data-k="ins1" x="206" y="306" font-size="16" fill="#1a1a1a"></text>
<text data-k="ins2" x="206" y="332" font-size="16" fill="#1a1a1a"></text>
<rect x="190" y="390" width="280" height="42" fill="#ffffff" stroke="#d4cfc8"/>
<text data-k="due" x="206" y="417" font-size="16" fill="#1a1a1a"></text>
<rect x="190" y="454" width="230" height="40" fill="#1a1a1a"/>
<text x="305" y="479" {MONO} font-size="12" fill="#fafaf8" text-anchor="middle" letter-spacing="1">CREATE ASSIGNMENT</text>
<g data-k="result" class="fade">
<line x1="190" x2="1010" y1="526" y2="526" stroke="#d4cfc8"/>
<text x="190" y="560" {MONO} font-size="12" font-weight="bold" letter-spacing="1.5" fill="#c8481a">SEND THIS LINK TO YOUR CLASS</text>
<rect x="190" y="574" width="820" height="42" fill="#f0ede8" stroke="#d4cfc8"/>
<text x="206" y="600" {MONO} font-size="13" fill="#1a1a1a">writer.provenancelabel.org/?assignment=k7Qm2x</text>
<text data-k="copy" x="994" y="600" {MONO} font-size="12" fill="#c8481a" text-anchor="end" letter-spacing="1">COPY LINK</text>
</g>
''' + note('call', (420, 616), 412, 676, ['One link for the whole class, by email or in your LMS.']), active=True)

# ── 2 · Write
s2 = svg("A student opens the assignment link in PL Writer, with the instructions above their document, and types a new sentence. The word totals along the bottom count up as they type.",
writer(doc='''<text data-k="l1" x="190" y="498" font-size="19" fill="#1a1a1a"></text>
<text data-k="l2" x="190" y="528" font-size="19" fill="#1a1a1a"></text>
<rect data-k="caret" class="caret" x="190" y="481" width="2" height="22" fill="#1a1a1a"/>
''' + note('call', (176, 512), 200, 600, ['Each keystroke is recorded as it happens,', 'timestamped by the server.']),
footer='<tspan data-k="total">214</tspan> words   ·   Typed <tspan data-k="typed">214</tspan>   ·   Pasted 0   ·   AI 0'))

# ── 3 · Paste
s3 = svg("The student pastes a quotation. PL Writer asks where it came from, AI, Mine or Quoted, and the student picks Quoted. The passage is marked Quoted and the totals show one quoted paste.",
writer(doc=L12 + f'''
<rect data-k="hi" class="fade" x="184" y="551" width="590" height="30" fill="#f0e6e0"/>
<g data-k="qtag" class="fade">
<rect x="180" y="551" width="3" height="30" fill="#6b6560"/>
<text x="800" y="571" {MONO} font-size="11" letter-spacing="1.5" fill="#6b6560" text-anchor="end">QUOTED</text>
</g>
<text data-k="ptext" class="fade" x="190" y="572" font-size="19" fill="#1a1a1a">“Memory is the treasury and guardian of all things.” — Cicero</text>
<rect data-k="caret" class="caret" x="190" y="555" width="2" height="22" fill="#1a1a1a"/>
<g data-k="pop" class="fade">
<rect x="190" y="596" width="440" height="84" fill="#ffffff" stroke="#1a1a1a"/>
<text x="208" y="622" {MONO} font-size="12" font-weight="bold" letter-spacing="1.5" fill="#c8481a">WHERE DID THIS COME FROM?</text>
<g class="pick"><rect x="208" y="636" width="64" height="30"/><text x="240" y="656" text-anchor="middle">AI</text></g>
<g class="pick"><rect x="284" y="636" width="80" height="30"/><text x="324" y="656" text-anchor="middle">MINE</text></g>
<g class="pick" data-k="q"><rect x="376" y="636" width="100" height="30"/><text x="426" y="656" text-anchor="middle">QUOTED</text></g>
</g>
''' + note('call', (172, 566), 208, 630, ['Every paste gets a source.', 'No answer? It counts as AI.']),
footer='<tspan data-k="total">234</tspan> words   ·   Typed 234   ·   Pasted <tspan data-k="pasted">0</tspan><tspan data-k="src"></tspan>   ·   AI 0'))

# ── 4 · AI
s4 = svg("In the student's own AI chat, they ask for a closing line, and the AI's reply is sent to PL Writer. It arrives in a panel beside the draft. The student clicks Insert, and the line goes into the document marked AI, with the AI total going up.",
writer(panel=IDLE + f'''
<g data-k="card" class="slide-r">
<rect x="864" y="150" width="310" height="180" fill="#f0ede8"/>
<text x="880" y="174" {MONO} font-size="11" letter-spacing="1" fill="#6b6560">SENT FROM YOUR CLAUDE · 2:14 PM</text>
<text x="880" y="208" font-size="17" fill="#1a1a1a">The river forgets its banks each</text>
<text x="880" y="232" font-size="17" fill="#1a1a1a">spring; the doorframe never did.</text>
<rect x="880" y="272" width="124" height="34" fill="#1a1a1a"/>
<text data-k="ins" x="942" y="294" {MONO} font-size="12" fill="#fafaf8" text-anchor="middle" letter-spacing="1">INSERT</text>
<text x="1016" y="294" {MONO} font-size="12" fill="#c8481a">Labeled AI if used</text>
</g>''',
doc=L12 + QUOTE_DONE + f'''
<rect data-k="aihi" class="fade" x="184" y="587" width="590" height="30" fill="#f0e6e0"/>
<g data-k="aitag" class="fade"><rect x="180" y="587" width="3" height="30" fill="#c8481a"/><text x="800" y="607" {MONO} font-size="11" letter-spacing="1.5" fill="#c8481a" text-anchor="end">AI</text></g>
<text data-k="aitext" class="fade" x="190" y="608" font-size="19" fill="#1a1a1a">The river forgets its banks each spring; the doorframe never did.</text>
<g data-k="chat" class="slide">
<rect x="70" y="214" width="480" height="400" fill="#ffffff" stroke="#b8b2aa" filter="url(#walk-shadow)"/>
<rect x="70" y="214" width="480" height="34" fill="#f0ede8"/>
<circle cx="88" cy="231" r="5" fill="#d4cfc8"/><circle cx="104" cy="231" r="5" fill="#d4cfc8"/><circle cx="120" cy="231" r="5" fill="#d4cfc8"/>
<text x="310" y="235" {MONO} font-size="12" fill="#6b6560" text-anchor="middle">Your AI · Claude</text>
<rect x="210" y="270" width="320" height="64" fill="#f0ede8"/>
<text x="226" y="297" font-size="16" fill="#1a1a1a">Can you suggest a closing line that</text>
<text x="226" y="320" font-size="16" fill="#1a1a1a">ties the flood line back to memory?</text>
<text x="90" y="376" {MONO} font-size="11" font-weight="bold" letter-spacing="1.5" fill="#6b6560">CLAUDE</text>
<text data-k="ai1" x="90" y="406" font-size="17" fill="#1a1a1a"></text>
<text data-k="ai2" x="90" y="432" font-size="17" fill="#1a1a1a"></text>
<rect x="90" y="552" width="250" height="38" fill="none" stroke="#1a1a1a"/>
<text data-k="send" x="215" y="576" {MONO} font-size="12" fill="#1a1a1a" text-anchor="middle" letter-spacing="1">SEND TO PL WRITER →</text>
</g>
''' + note('n1', (1000, 330), 880, 410, ['It waits beside the draft.', 'Nothing goes in until the', 'student chooses.'])
    + note('n2', (172, 602), 208, 660, ['Inserted, it counts as AI. Automatically.']),
footer='<tspan data-k="total">244</tspan> words   ·   Typed 234   ·   Pasted 1 (quoted)   ·   AI <tspan data-k="ai">0</tspan>'))

# The finished document, as the student turns it in (end of scene 4).
DOC_DONE = L12 + QUOTE_DONE + f"""
<rect x="184" y="587" width="590" height="30" fill="#f0e6e0"/>
<rect x="180" y="587" width="3" height="30" fill="#c8481a"/>
<text x="800" y="607" {MONO} font-size="11" letter-spacing="1.5" fill="#c8481a" text-anchor="end">AI</text>
<text x="190" y="608" font-size="19" fill="#1a1a1a">The river forgets its banks each spring; the doorframe never did.</text>"""
FOOT_DONE = '255 words   ·   Typed 234   ·   Pasted 1 (quoted)   ·   AI 11'
PANEL_DONE = f"""<rect x="864" y="150" width="310" height="180" fill="#f0ede8"/>
<text x="880" y="174" {MONO} font-size="11" letter-spacing="1" fill="#6b6560">SENT FROM YOUR CLAUDE · 2:14 PM</text>
<text x="880" y="208" font-size="17" fill="#1a1a1a">The river forgets its banks each</text>
<text x="880" y="232" font-size="17" fill="#1a1a1a">spring; the doorframe never did.</text>
<text x="880" y="294" {MONO} font-size="12" fill="#6b6560" letter-spacing="1">INSERTED ✓</text>"""

# The label numbers, from the story's totals: 234 typed, 10 quoted, 11 AI of 255 words.
HUMAN, AI = 96, 4
ROWS = [('Typed', '92%'), ('Pasted · quoted', '4%'), ('Claude AI session', '4%')]

def bar(x, y, w, k=None):
    kk = f' data-k="{k}" class="grow"' if k else ''
    return (f'<rect x="{x}" y="{y}" width="{w}" height="10" rx="5" fill="#e8e3dc"/>'
            f'<rect{kk} x="{x}" y="{y}" width="{round(w*HUMAN/100)}" height="10" rx="5" fill="#2d5016"/>')

DIALOG_TOP = f"""<rect data-k="dim" class="dim" x="0" y="44" width="1200" height="706" fill="#1a1a1a"/>"""
def dialog(inner, k='dlg', cls='fade'):
    return f"""<g data-k="{k}" class="{cls}">
<rect x="330" y="150" width="540" height="400" fill="#ffffff" stroke="#1a1a1a"/>
<text x="354" y="186" {MONO} font-size="11" letter-spacing="1" fill="#6b6560">ESSAY 2: MEMORY AND EVIDENCE · TO PROF. EXAMPLE</text>
{inner}
</g>"""

ASK = f"""<text x="354" y="226" {MONO} font-size="22" fill="#1a1a1a">Turn in this version?</text>
<text x="354" y="262" font-size="15" fill="#6b6560">This makes a Provenance Label for your document as it is now</text>
<text x="354" y="284" font-size="15" fill="#6b6560">and sends both to Prof. Example. You can keep writing and</text>
<text x="354" y="306" font-size="15" fill="#6b6560">turn in again.</text>
<text x="354" y="350" {MONO} font-size="11" letter-spacing="1" fill="#6b6560">YOUR LABEL WILL READ ABOUT:</text>
<g data-k="split" class="fade"><text x="354" y="386" {MONO} font-size="22" fill="#1a1a1a">Human {HUMAN}% · AI {AI}%</text></g>
{bar(354, 400, 492, 'bar')}
<rect x="354" y="440" width="130" height="38" fill="#1a1a1a"/>
<text x="419" y="464" {MONO} font-size="12" fill="#fafaf8" text-anchor="middle" letter-spacing="1">TURN IN</text>
<rect x="496" y="440" width="150" height="38" fill="none" stroke="#1a1a1a"/>
<text x="571" y="464" {MONO} font-size="12" fill="#1a1a1a" text-anchor="middle" letter-spacing="1">KEEP WRITING</text>"""

rows = ''.join(f'<text x="354" y="{352+26*i}" font-size="16" fill="#1a1a1a">{n}</text><text x="846" y="{352+26*i}" {MONO} font-size="14" fill="#1a1a1a" text-anchor="end">{v}</text>' for i,(n,v) in enumerate(ROWS))
DONE = f"""<text x="354" y="226" {MONO} font-size="22" fill="#2a7a4b">✓ Turned in · PL-000041</text>
<text x="354" y="252" {MONO} font-size="12" fill="#6b6560">Oct 19, 9:04 PM</text>
<text x="354" y="294" {MONO} font-size="22" fill="#1a1a1a">Human {HUMAN}% · AI {AI}%</text>
{bar(354, 308, 492)}
{rows}
<text x="354" y="452" font-size="15" fill="#6b6560">Only you and your professor can see this label.</text>
<rect x="354" y="484" width="170" height="38" fill="#1a1a1a"/>
<text x="439" y="508" {MONO} font-size="12" fill="#fafaf8" text-anchor="middle" letter-spacing="1">DOWNLOAD FILE</text>
<rect x="536" y="484" width="100" height="38" fill="none" stroke="#1a1a1a"/>
<text x="586" y="508" {MONO} font-size="12" fill="#1a1a1a" text-anchor="middle" letter-spacing="1">DONE</text>"""

# ── 5 · Label
s5 = svg("The student clicks Turn in. Before anything is sent, PL Writer shows what the label will read: Human 96%, AI 4%, worked out from the record.",
writer(panel=PANEL_DONE, doc=DOC_DONE, footer=FOOT_DONE) + '\n' + DIALOG_TOP + '\n' + dialog(ASK)
 + note('call', (846, 405), 892, 382, ['Worked out from', 'the record, not', 'estimated.']))

# ── 6 · Turn in
TOP_DONE = f"""<g data-k="topa" class="fade on"><text x="1040" y="77" {MONO} font-size="13" fill="#6b6560" text-anchor="end">Saved · recording</text></g>
<g data-k="topb" class="fade"><text x="1040" y="77" {MONO} font-size="13" fill="#2a7a4b" text-anchor="end">✓ Turned in · PL-000041</text></g>
<rect x="1060" y="58" width="112" height="28" fill="#1a1a1a"/>
<text data-k="tbtn" x="1116" y="77" {MONO} font-size="11" fill="#fafaf8" text-anchor="middle" letter-spacing="1">TURN IN</text>"""
s6 = svg("The student confirms. The dialog shows Turned in, PL-000041, with the label's split and breakdown: typed 92%, pasted and quoted 4%, Claude AI session 4%. Only the student and professor can see it. The top bar now says Turned in.",
writer(panel=PANEL_DONE, doc=DOC_DONE, footer=FOOT_DONE, top=TOP_DONE) + '\n'
 + DIALOG_TOP.replace('class="dim"', 'class="dim on"') + '\n'
 + f'<g data-k="dlg" class="fade on">' + dialog(ASK.replace('class="grow"', 'class="grow on"').replace('data-k="split" class="fade"', 'class="fade on"'), k='ask', cls='fade on') + dialog(DONE, k='done') + '</g>'
 + note('call', (990, 104), 872, 178, ['Your professor gets this exact', 'version and its label. Turn in', 'again, and the latest counts.']))

# ── 7 · Read
students = [('Avery Lin', 'Oct 19, 9:04 PM', 'On time', '#2a7a4b', True), ('Jordan Ellis', 'Oct 20, 11:41 PM', 'On time', '#2a7a4b', True),
            ('Sam Okafor', 'Oct 18, 4:15 PM · 2 earlier', 'On time', '#2a7a4b', True), ('Riley Park', 'Oct 21, 8:30 AM', 'Late', '#c8481a', True),
            ('Morgan Diaz', 'Oct 20, 6:02 PM', 'On time', '#2a7a4b', True), ('casey.n@example.edu', '', 'Not turned in', '#6b6560', False)]
LIST = ''
for i,(n,when,st,col,read) in enumerate(students):
    y = 290 + 50*i
    LIST += f'<line x1="190" x2="1010" y1="{y-34}" y2="{y-34}" stroke="#f0ede8" stroke-width="2"/>'
    LIST += f'<text x="190" y="{y}" font-size="17" fill="{"#1a1a1a" if read else "#6b6560"}">{n}</text>'
    LIST += f'<text x="560" y="{y}" {MONO} font-size="13" fill="#6b6560">{when}</text><text x="800" y="{y}" {MONO} font-size="13" fill="{col}">{st}</text>'
    if read: LIST += f'<text x="1010" y="{y}" {MONO} font-size="13" fill="#c8481a" text-anchor="end">Read →</text>'
lrows = ''.join(f'<text x="816" y="{326+24*i}" font-size="14" fill="#1a1a1a">{n}</text><text x="1124" y="{326+24*i}" {MONO} font-size="13" fill="#1a1a1a" text-anchor="end">{v}</text>'
                for i,(n,v) in enumerate(ROWS + [('Writing time', '6 h 40 min'), ('Sessions', '9 over 17 days'), ('Pastes', '1 · quoted')]))
s7 = svg("Back on the professor's assignment page, a row per student shows who turned in, on time or late. The professor opens Avery Lin's paper. It appears frozen as turned in, beside its Provenance Label, which is checked and marked Verified.",
browser('registry.provenancelabel.org/dashboard/classes', 'prof') + f"""
<g data-k="list" class="fade on">
<text x="190" y="96" {MONO} font-size="13" fill="#c8481a">← EDU 710 · Research Writing</text>
<text x="190" y="140" {MONO} font-size="30" fill="#1a1a1a">Essay 2: Memory and evidence</text>
<text x="190" y="170" font-size="16" fill="#6b6560">Due Oct 20, 11:59 PM</text>
<text x="190" y="228" {MONO} font-size="12" font-weight="bold" letter-spacing="1.5" fill="#c8481a">STUDENTS · 5 OF 7 TURNED IN</text>
{LIST}
</g>
<g data-k="reader" class="fade">
<text x="60" y="88" {MONO} font-size="13" fill="#c8481a">← Essay 2: Memory and evidence</text>
<text x="60" y="126" {MONO} font-size="20" fill="#1a1a1a">Avery Lin · turned in Oct 19, 9:04 PM · On time</text>
<rect x="60" y="150" width="700" height="560" fill="#ffffff" stroke="#d4cfc8"/>
<text x="100" y="204" font-size="26" fill="#1a1a1a">What the river remembers</text>
<g fill="#d4cfc8"><rect x="100" y="232" width="620" height="10" rx="2"/><rect x="100" y="254" width="600" height="10" rx="2"/><rect x="100" y="276" width="616" height="10" rx="2"/><rect x="100" y="298" width="420" height="10" rx="2"/></g>
<g font-size="17" fill="#1a1a1a">
<text x="100" y="346">My grandmother kept the flood line penciled on the kitchen</text>
<text x="100" y="372">doorframe, a record no one had asked her to keep.</text>
<text x="100" y="404">“Memory is the treasury and guardian of all things.” — Cicero</text>
<text x="100" y="436">The river forgets its banks each spring; the doorframe never did.</text>
</g>
<text x="100" y="684" {MONO} font-size="11" fill="#6b6560">Frozen at turn in · SHA-256 3f9a…c21e</text>
<rect x="800" y="150" width="340" height="44" fill="#1a1a1a"/>
<text x="816" y="178" {MONO} font-size="13" font-weight="bold" fill="#fafaf8" letter-spacing="1">PROVENANCE LABEL</text>
<text x="1124" y="178" {MONO} font-size="13" font-weight="bold" fill="#fafaf8" text-anchor="end">PL-000041</text>
<rect x="800" y="194" width="340" height="304" fill="#fafaf8" stroke="#d4cfc8"/>
<text x="816" y="240" {MONO} font-size="28" font-weight="bold" fill="#2d5016">{HUMAN}%</text>
<text x="1124" y="240" {MONO} font-size="28" font-weight="bold" fill="#1a1a1a" text-anchor="end">{AI}%</text>
<text x="816" y="260" {MONO} font-size="11" fill="#6b6560">HUMAN</text>
<text x="1124" y="260" {MONO} font-size="11" fill="#6b6560" text-anchor="end">AI</text>
{bar(816, 274, 308)}
{lrows}
<g data-k="chk" class="fade"><text x="970" y="548" {MONO} font-size="13" fill="#6b6560" text-anchor="middle">Checking against the record…</text></g>
<g data-k="ver" class="fade">
<rect x="800" y="514" width="340" height="66" fill="#e6f0e9" stroke="#2a7a4b"/>
<text x="816" y="540" {MONO} font-size="14" font-weight="bold" fill="#2a7a4b">✓ Verified</text>
<text x="816" y="564" font-size="14" fill="#2a7a4b">The file matches its label; the record is unbroken.</text>
</g>
</g>
""" + note('call', (800, 547), 470, 620, ['Checked against the record', 'before you see it.']))

ROLE = {'prof': 'Professor', 'student': 'Student'}
TABS = [('Assign','prof'),('Write','student'),('Paste','student'),('AI','student'),('Label','student'),('Turn in','student'),('Read','prof')]
tabs = '\n'.join(
    f'<li><button type="button" class="walk-tab" data-role="{r}" title="{ROLE[r]}"><span>{i+1}</span><b>{n}</b></button></li>'
    for i,(n,r) in enumerate(TABS))

COPY = [
 ("Make an assignment, send one link", "Give it a title, instructions and a due date. You get one link for the whole class, to email or post in your LMS."),
 ("Students write, and every edit is recorded", "Students open the link and write in their browser, over as many sessions as they need. Each edit is saved as it happens, timestamped by the server and chained so it can't be quietly rewritten later."),
 ("Every paste is asked where it came from", "Paste something in and PL Writer asks: is this AI, the student's own, or a quote? A paste with no answer counts as AI."),
 ("AI help comes in labeled", "Students connect the AI they already use: Claude today, with ChatGPT and others on the way. When their AI sends a passage, it waits beside the draft. If the student inserts it, it's counted as AI automatically. If they don't, nothing changes."),
 ("Before turning in, the student sees the label", "Turn in first shows the split the label will carry, worked out from the record: how much was typed, pasted with a source, or came from AI. It's a measurement, not an estimate."),
 ("Turn in sends the text and its label together", "One click makes the Provenance Label and sends that exact version to you. Students can keep writing and turn in again: the latest counts, with earlier ones listed. Only the student and you can see a turn-in label."),
 ("Read each paper beside its verified label", "Turned-in work arrives frozen at the moment it was sent, next to its label, which is checked against the writing record before you see it. You're not reading a probability score. You're reading what happened."),
]
copy = '\n'.join(
    f'<div class="walk-copy{" active" if i==0 else ""}">\n<h3><span class="walk-role" data-role="{TABS[i][1]}">{ROLE[TABS[i][1]]}</span>{i+1} · {h}</h3>\n<p>{p}</p>\n</div>'
    for i,(h,p) in enumerate(COPY))

SCENES = '\n'.join([s1, s2, s3, s4, s5, s6, s7])
out = f'''<div class="walk" id="walk">
<!-- Generated by scripts/walkthrough_scenes.py: scenes share the browser frame, the PL Writer shell and the note style. -->
<ol class="walk-tabs" aria-label="Walkthrough steps">
{tabs}
</ol>
<div class="walk-stage">
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><filter id="walk-shadow" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="6" stdDeviation="10" flood-color="#1a1a1a" flood-opacity="0.18"/></filter></defs></svg>
{SCENES}
</div>
<div class="walk-foot">
<div>
{copy}
</div>
<div class="walk-ctrl">
<button type="button" class="walk-play">Play</button>
<button type="button" class="walk-next">Next →</button>
</div>
</div>
<p class="walk-note">Illustration. The class, names and text are made up. A slate frame is the professor's screen; a light frame is the student's. The dark notes are commentary, not part of PL Writer.</p>
</div>'''
# indent for the page
print('\n'.join(('        ' + l) if l.strip() else l for l in out.split('\n')))
