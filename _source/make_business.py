"""Build the UNFK Business home page from Cameron's copy.

Copy is used word for word. Only change: spaced em dashes become spaced hyphens.
Each block between '---' lines is a section; THEMES sets its look.
Usage: python3 make_business.py copy.md template.html out.html
"""
import re, html, sys

LINKS = {
    "Explore what's possible": '#help',
    'Discover the book': 'https://unfkmedia.com/golf-business/',
    'Explore working with me': '/call/',
    'Join the UNFK Business Letter': 'LETTER-SIGNUP-NEEDED',
}
THEMES = ['hero', 'white', 'black', 'warm', 'help', 'book', 'work', 'letter', 'last']

src = open(sys.argv[1]).read().replace(' — ', ' - ')
blocks = [b.strip('\n') for b in src.split('\n---\n')]
assert len(blocks) == len(THEMES), len(blocks)

def inline(t):
    t = html.escape(t, quote=False)
    return re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)

PAIR = re.compile(r"^(I'm interested in what works|Customers|Assets|Commercial results)")

def para(s):
    if s.startswith('**') and s.endswith('**'):
        label = s.strip('*')
        if label in LINKS:
            return f'<p class="cta"><a class="btn" href="{LINKS[label]}">{inline(label)}</a></p>'
        return f'<p class="key">{inline(label)}</p>'
    if PAIR.match(s):
        return f'<p class="pair">{inline(s)}</p>'
    return f'<p>{inline(s)}</p>'

def render(block, theme, idx):
    lines = [l.strip() for l in block.split('\n')]
    head, intro, cards, outro = [], [], [], []
    cur = None
    i = 0
    while i < len(lines):
        s = lines[i]; i += 1
        if not s: continue
        if s == '**UNFK. BUSINESS**': continue           # shown as the header wordmark
        if s == 'BUSINESS. WITHOUT THE BULLSHIT.':
            head.append(f'<p class="eyebrow">{inline(s)}</p>'); continue
        if s.startswith('# '):
            head.append(f'<h1>{inline(s[2:])}</h1>'); continue
        if s.startswith('## '):
            head.append(f'<h2>{inline(s[3:])}</h2>'); continue
        if s == '**UNF#CK YOUR GOLF BUSINESS**':
            sub = lines[i + 1]; i += 2
            head.append(f'<h3 class="title">UnF#ck<br>Your Golf<br>Business</h3><p class="sub">{inline(sub)}</p>')
            continue
        if s.startswith('### '):
            cur = {'h': s[4:], 'p': []}; cards.append(cur); continue
        if s.startswith('**') and s.strip('*') in LINKS and cards:
            outro.append(para(s)); cur = None; continue
        if cur is not None:
            cur['p'].append(para(s))
        else:
            intro.append(para(s))
    sid = {'help': ' id="help"', 'work': ' id="work"', 'letter': ' id="letter"'}.get(theme, '')

    card_html = ''
    if cards:
        items = []
        for n, c in enumerate(cards, 1):
            items.append(f'<li class="card"><span class="num">{n:02d}</span><h3>{inline(c["h"])}</h3>{"".join(c["p"])}</li>')
        card_html = f'<ul class="cards cards--{len(cards)}">{"".join(items)}</ul>'

    H, I, O = '\n'.join(head), '\n'.join(intro), '\n'.join(outro)
    if theme == 'hero':
        return f'<section class="s s--warm hero"><div class="wrap"><div class="hero__grid"><div class="hero__text">{H}\n{I}</div><div class="hero__art" aria-hidden="true"><span>UNFK<i>.</i></span></div></div></div></section>'
    if theme == 'book':
        return (f'<section class="s s--orange dots"><div class="wrap"><div class="feature">'
                f'<div>{H}\n{I}</div>'
                f'<img src="/covers/unfck-your-golf-business.jpg" width="600" height="900" alt="Cover of UnF#ck Your Golf Business by Cameron Strachan" loading="lazy"></div></div></section>')
    if theme in ('help', 'work'):
        cls = 's--white' if theme == 'help' else 's--black dots'
        return f'<section class="s {cls}"{sid}><div class="wrap"><div class="lead">{H}\n{I}</div>{card_html}{O}</div></section>'
    if theme == 'letter':
        return f'<section class="s s--warm"{sid}><div class="wrap"><div class="letter">{H}\n{I}</div></div></section>'
    cls = {'white': 's--white', 'black': 's--black dots', 'warm': 's--warm', 'last': 's--warm last'}[theme]
    return f'<section class="s {cls}"><div class="col">{H}\n{I}</div></section>'

body = '\n\n'.join(render(b, t, k) for k, (b, t) in enumerate(zip(blocks, THEMES)))
# sign-off styling
body = (body.replace('<p>Go for it,</p>', '<p class="sign">Go for it,</p>')
            .replace('<p class="key">Cameron Strachan</p>', '<p class="sign-name">Cameron Strachan</p>')
            .replace('<p>Founder, UNFK Business</p>', '<p class="sign-role">Founder, UNFK Business</p>')
            .replace('<p>Queensland, Australia</p>', '<p class="sign-place">Queensland, Australia</p>'))
page = open(sys.argv[2]).read().replace('{{BODY}}', body)
open(sys.argv[3], 'w').write(page)
print('em dashes left:', page.count('—'), '| sections:', len(blocks), '| placeholders:', page.count('-NEEDED'))
