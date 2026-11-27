"""Build /call/ (private consulting sales page) from Cameron's copy, word for word.
Usage: python3 make_call.py call_copy.md template.html out.html
"""
import re, html, sys

CHECKOUT = 'CALL-CHECKOUT-URL-NEEDED'
THEMES = ['hero', 'white', 'black', 'warm', 'white', 'black', 'offer', 'last']
BIG = {'My time.', 'My experience.', 'My ideas.'}

src = open(sys.argv[1]).read().replace(' — ', ' - ')
blocks = [b.strip('\n') for b in src.split('\n---\n')]
assert len(blocks) == len(THEMES), len(blocks)

def inline(t):
    return re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', html.escape(t, quote=False))

def render(block, theme):
    out, in_list = [], False
    for s in [l.strip() for l in block.split('\n')]:
        if not s:
            if in_list: out.append('</ul>'); in_list = False
            continue
        if s.startswith('- '):
            if not in_list:
                out.append(f'<ul class="{"incl" if theme == "offer" else "ticks"}">'); in_list = True
            out.append(f'<li>{inline(s[2:])}</li>'); continue
        if in_list: out.append('</ul>'); in_list = False
        if s.startswith('UNFK. BUSINESS |'):
            out.append(f'<p class="eyebrow">{inline(s)}</p>')
        elif s.startswith('# '):
            out.append(f'<h1>{inline(s[2:])}</h1>')
        elif s.startswith('## '):
            out.append(f'<h2>{inline(s[3:])}</h2>')
        elif s == '**Give me an hour. Let\'s see what we can come up with.**':
            out.append(f'<p class="lede">{inline(s.strip("*"))}</p>')
        elif s == '**One-on-one with Cameron Strachan**':
            out.append(f'<p class="who">{inline(s.strip("*"))}</p>')
        elif s == '**US$1,000**':
            out.append('<p class="price">US$1,000</p>')
        elif s == '**BOOK YOUR PRIVATE SESSION**':
            out.append(f'<a class="btn btn--big" href="{CHECKOUT}">Book your private session</a>')
        elif s.startswith('Once you\'ve booked'):
            out.append(f'<p class="small">{inline(s)}</p>')
        elif s == 'Go for it,':
            out.append('<p class="sign">Go for it,</p>')
        elif s == '**Cameron Strachan**':
            out.append('<p class="sign-name">Cameron Strachan</p>')
        elif s == 'Founder, UNFK Business':
            out.append('<p class="sign-role">Founder, UNFK Business</p>')
        elif s == 'Queensland, Australia':
            out.append('<p class="sign-place">Queensland, Australia</p>')
        elif s in BIG:
            out.append(f'<p class="pair">{inline(s)}</p>')
        else:
            out.append(f'<p>{inline(s)}</p>')
    if in_list: out.append('</ul>')
    body = '\n'.join(out)
    if theme == 'hero':
        return f'<section class="s s--warm hero call-hero"><div class="col">\n{body}\n<p class="cta"><a class="btn" href="#book">Book a private conversation</a></p>\n</div></section>'
    if theme == 'offer':
        return f'<section class="s s--orange dots" id="book"><div class="wrap"><div class="book-card">\n{body}\n</div></div></section>'
    cls = {'white': 's--white', 'black': 's--black dots', 'warm': 's--warm', 'last': 's--warm'}[theme]
    return f'<section class="s {cls}"><div class="col">\n{body}\n</div></section>'

body = '\n\n'.join(render(b, t) for b, t in zip(blocks, THEMES))
t = open(sys.argv[2]).read()
t = re.sub(r'<title>.*?</title>', '<title>Private business conversations | UNFK Business</title>', t)
t = re.sub(r'<meta name="description" content=".*?">', '<meta name="description" content="Want to run your business past me? Give me an hour. A private one-on-one business conversation with Cameron Strachan.">', t)
t = t.replace('<a class="top__call" href="/call/">Book a conversation &rarr;</a>', '<a class="top__call" href="#book">Book your session &rarr;</a>')
open(sys.argv[3], 'w').write(t.replace('{{BODY}}', body))
print('em dashes:', body.count('—'), '| placeholders:', body.count('-NEEDED'))
