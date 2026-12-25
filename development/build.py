from pathlib import Path
from contents import sections
import html, re, base64, os, sys
root = Path(__file__).resolve().parent
out = root.parent / 'docs'
out.mkdir(exist_ok=True)
def read(name):
    return (root/name).read_text(encoding='utf-8')
def png(name):
    return 'data:image/png;base64,'+base64.b64encode((root/name).read_bytes()).decode()
blocks = {
    '@flow': """<figure class="fileflow"><figcaption>Where does index.html go?</figcaption>
    <ol>
    <li><b>Save</b><div><strong>Working file</strong>Dreamweaver writes index.html to your local folder.</div><aside>Local preview<br>Open the saved file in a browser.</aside></li>
    <li><b>Commit</b><div><strong>Local history</strong>GitHub Desktop records a snapshot on your computer.</div></li>
    <li><b>Push</b><div><strong>Repository on GitHub</strong>Your commit reaches the remote branch.</div><aside>Private practice<br>Stop here for book exercises.</aside></li>
    <li><b>Deploy</b><div><strong>Published portfolio</strong>GitHub Pages builds the site from a configured source.</div><aside>Live website<br>Open the public site URL in a browser.</aside></li>
    </ol><p>Only the portfolio follows the last arrow. Pull brings remote changes back to your computer.</p></figure>""",
    '@tree': """<pre aria-label="Example folder layout"><code>web-practice/
├── README.md
├── Lessons/
│   └── README.md
└── Project/
    └── README.md</code></pre>""",
    '@sample': '<pre><code>'+html.escape("""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Setup test</title>
</head>
<body>
  <h1>Setup successful</h1>
</body>
</html>""")+'</code></pre>',
    '@versions': """<table class="versions"><caption>Which heading is available?</caption>
    <thead><tr><th scope="col">After</th><th scope="col">Local file</th><th scope="col">Latest local commit</th><th scope="col">GitHub.com</th></tr></thead>
    <tbody><tr><th scope="row">Save</th><td>New</td><td>Old</td><td>Old</td></tr>
    <tr><th scope="row">Commit</th><td>New</td><td>New</td><td>Old</td></tr>
    <tr><th scope="row">Push</th><td>New</td><td>New</td><td>New</td></tr></tbody></table>"""
}
def inline(text):
    text = html.escape(text)
    return re.sub(r'\[([^\]]+)\]\(((?:#|https://)[^)]*)\)',r'<a href="\2">\1</a>',text)

def format_body(lines):
    result = []
    listing = None
    first_task = True
    for line in lines:
        kind = 'tasks' if line.startswith('[] ') else 'items' if line.startswith('- ') else None
        if kind != listing:
            if listing:
                result.append('</ul>')
            if kind == 'tasks' and first_task:
                result.append('<p class="resetnote">Check items as you go. Checkmarks clear when you leave this topic or reload it.</p>')
                first_task = False
            if kind:
                result.append(f'<ul class="{kind}">')
            listing = kind
        if kind == 'tasks':
            result.append('<li><label><input type="checkbox" autocomplete="off"><span>'+inline(line[3:])+'</span></label></li>')
        elif kind:
            result.append('<li>'+inline(line[2:])+'</li>')
        elif line in blocks:
            result.append(blocks[line])
        elif line.startswith('? '):
            q,a = line[2:].split(' | ')
            result.append(f'<details class="answer"><summary>{inline(q)}</summary><p>{inline(a)}</p></details>')
        else:
            for prefix,tag in [('### ','h3'),('## ','h2'),('! ','aside'),('','p')]:
                if line.startswith(prefix):
                    result.append(f'<{tag}>{inline(line[len(prefix):])}</{tag}>')
                    break
    if listing:
        result.append('</ul>')
    return ''.join(result)
entries = []
for name in ['front','lessons','supplements','project','reference']:
    entries.extend(block.splitlines() for block in read(name+'.txt').strip().split('\n---\n'))
ids = [item[0] for item in entries]
assert len(set(ids)) == len(entries) == sum(len(items) for _,items in sections)
side = full = pages = ''
k = 0
for i,(title,items) in enumerate(sections):
    side += f'<section class="sidebar-unit"><h2><a href="#part{i}">{title}</a></h2><ul>'
    full += f'<section id="part{i}"><h2>{title}</h2><ul>'
    for j,item in enumerate(items,1):
        key,*body = entries[k]
        label = {2:f'Lesson {j} — ',3:f'S{j:02} — '}.get(i,'')
        link = f'<li><a href="#{key}"><b>{label}</b>{item}</a></li>'
        side += link
        full += link
        prev = ids[k-1] if k else 'toc'
        nxt = ids[k+1] if k+1<len(ids) else 'cover'
        steps = f'<nav class="steps"><a href="#{prev}">Previous</a><a href="#toc">Contents</a><a href="#{nxt}">{"Next" if nxt!="cover" else "Cover"}</a></nav>'
        pages += f'<article class="guide" tabindex="-1" id="{key}" data-page="{k+3}"><small>{title} · Review draft</small><h1>{label}{item}</h1>{format_body(body)}{steps}</article>'
        k += 1
    side += '</ul></section>'
    full += '</ul></section>'
script = """
const panel=document.querySelector('.contents-panel'), small=matchMedia('(max-width:900px)');
function size(){panel.open=!small.matches}
size();small.addEventListener('change',size);
panel.addEventListener('click',e=>{if(small.matches&&e.target.closest('a'))panel.open=false});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&small.matches&&panel.open){panel.open=false;panel.querySelector('summary').focus()}});
function highlight(){for(const a of panel.querySelectorAll('a')){if(a.hash===location.hash)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current')}}
const pane=document.querySelector('main'),bookTitle=document.title;
function resetPractice(){
    for(const box of pane.querySelectorAll('.tasks input:checked')) box.checked=false;
    for(const answer of pane.querySelectorAll('.answer[open]')) answer.open=false;
}
addEventListener('pageshow',resetPractice);
function openPage(){
    resetPractice();
    const target=document.getElementById(location.hash.slice(1));
    const page=target?.closest('main > *') || document.getElementById('cover');
    for(const el of pane.children)el.classList.toggle('inactive',el!==page);
    document.title=page.id==='cover'?bookTitle:page.querySelector('h1').textContent+' | Dreamweaver Companion';
    highlight();
    if(page.id==='toc'&&target!==page)target.scrollIntoView({behavior:'instant'});
    else window.scrollTo({top:0,behavior:'instant'});
    if(location.hash){page.tabIndex=-1;page.focus({preventScroll:true})}
}
addEventListener('hashchange',openPage);openPage();
"""
doc = read('layout.html')
for key,value in dict(style=read('reader.css'),sidebar=side,contents=full,pages=pages,art=png('cover-art.png'),logo=png('lu.png'),script=script).items():
    doc = doc.replace('{{'+key+'}}',value)
assert set(re.findall('href="#([^"]+)"',doc)) <= set(re.findall(' id="([^"]+)"',doc))
target = out/'index.html'
target.write_text(doc,encoding='utf-8')
if '--test' in sys.argv or '--pdf' in sys.argv:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.getenv('CHROMIUM'))
        p = browser.new_page(reduced_motion='reduce')
        p.goto(target.as_uri())
        for width in (1280,375):
            p.set_viewport_size(dict(width=width,height=820))
            assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
            if width==375:
                p.click('.contents-panel > summary')
            p.click('.sidebar-unit a[href="#lesson6"]')
            p.click('#lesson6 a[href="#extract"]')
            assert p.evaluate('location.hash')=='#extract'
            for slug in ['materials','workspace','downloads','local-remote']:
                p.goto(target.as_uri()+'#'+slug)
                box = p.locator('#'+slug+' input').first
                box.check()
                assert box.is_checked()
                p.reload()
                assert not box.is_checked()
                box.check()
                p.goto(target.as_uri()+'#toc')
                p.go_back()
                p.wait_for_selector('#'+slug+':visible')
                assert not box.is_checked()
            for slug in ids+['toc','cover']:
                p.goto(target.as_uri()+'#'+slug)
                p.wait_for_selector('#'+slug+':visible',timeout=2000)
                assert p.locator('main > :visible').count()==1
                assert p.evaluate('document.documentElement.scrollWidth<=innerWidth'),slug
        if '--pdf' not in sys.argv:
            browser.close()
            sys.exit(0)
        p.set_viewport_size(dict(width=1280,height=820))
        p.goto(target.as_uri())
        p.emulate_media(media='print')
        print(p.eval_on_selector_all('.guide',"""els=>els.map(e=>[e.id,e.querySelector('.steps').previousElementSibling.getBoundingClientRect().bottom-e.getBoundingClientRect().top]).filter(x=>x[1]>735)"""))
        p.pdf(path=str(out/'Dreamweaver-Companion.pdf'), print_background=True, prefer_css_page_size=True, outline=True, tagged=True)
        browser.close()
