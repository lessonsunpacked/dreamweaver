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
def format_body(lines):
    result = ''
    listing = False
    for line in lines:
        bullet = line.startswith('- ')
        if bullet != listing:
            result += '<ul>' if bullet else '</ul>'
            listing = bullet
        tag = 'li' if bullet else 'h2' if line.startswith('## ') else 'p'
        line = html.escape(line.removeprefix('- ').removeprefix('## '))
        line = re.sub(r'\[([^\]]+)\]\(((?:#|https://)[^)]*)\)',r'<a href="\2">\1</a>',line)
        result += f'<{tag}>{line}</{tag}>'
    return result + ('</ul>' if listing else '')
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
function openPage(){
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
                p.click('summary')
            p.click('.sidebar-unit a[href="#lesson6"]')
            p.click('#lesson6 a[href="#extract"]')
            assert p.evaluate('location.hash')=='#extract'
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
