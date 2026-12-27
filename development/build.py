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
    '@flow': """<figure class="fileflow"><figcaption>Follow your home page from your computer to the web</figcaption>
    <ol>
    <li><b>Save</b><div><strong>Dreamweaver</strong>Edit project/index.html on your computer.</div><aside>Local preview<br>Check your work before sharing it.</aside></li>
    <li><b>Upload</b><div><strong>GitHub.com</strong>Place a copy of index.html at the top of the portfolio repository.</div><aside>Repository URL<br>See the files you uploaded.</aside></li>
    <li><b>Publish</b><div><strong>GitHub Pages</strong>Serve the uploaded copy as your home page.</div><aside>Live website URL<br>See what a visitor sees.</aside></li>
    </ol><p>Saving in Dreamweaver changes only your local copy. Once Pages is on, uploading and committing a revision starts the next publication.</p></figure>""",
}

blocks['@html-preview'] = '''<figure class="dw-demo tab-demo">
<figcaption>What the browser shows</figcaption>
<div class="dw-tab"><span>City Guide</span> Browser tab</div>
<div class="dw-body"><strong>Weekend Tours</strong><b>Tea &amp; Tours</b>Meet at <b>10 a.m.</b></div></figure>'''
blocks['@scss-flow'] = '''<figure class="fileflow"><figcaption>Which file should I edit?</figcaption>
<ol>
<li><b>Include</b><div><strong>Sass/_base.scss</strong>Supplied partial</div><aside>Input<br>Shared rules from the book</aside></li>
<li><b>Edit</b><div><strong>Sass/favorite-styles.scss</strong>Import the partial and add your rules.</div><aside>Source<br>Save your edits here.</aside></li>
<li><b>Compile</b><div><strong>favorite-styles.css</strong>Dreamweaver generates this file.</div><aside>Output<br>Check its location.</aside></li>
<li><b>Preview</b><div><strong>myfirstpage.html</strong>The page links to the generated CSS.</div><aside>Browser<br>Refresh to test the result.</aside></li>
</ol></figure>'''
blocks['@wire-example'] = '''<figure class="dw-demo">
<figcaption>One task at two widths — find the meeting point</figcaption>
<div class="dw-views"><div><strong>Desktop</strong><div class="dw-frame"><div>Tour name</div><div class="dw-pair"><span class="dw-photo">Tour photo</span><span>Meeting point<br>East entrance</span></div><div>Tour details</div></div></div>
<div><strong>Phone</strong><div class="dw-frame"><div>Tour name</div><div>Meeting point<br>East entrance</div><div class="dw-photo">Tour photo</div><div>Tour details</div></div></div></div>
</figure>'''
blocks['@content-map'] = '''<table class="versions dw-table"><caption>Lesson 8 • From resources to finished pages</caption>
<thead><tr><th scope="col">Page to create</th><th scope="col">Source in resources</th><th scope="col">What to practice</th></tr></thead>
<tbody><tr><th scope="row">tours.html</th><td>favorite-tours.rtf</td><td>Headings, paragraphs and cards</td></tr>
<tr><th scope="row">cruises.html</th><td>cruise-tips.rtf<br>favorite-cruises.rtf</td><td>Ordered and unordered lists</td></tr>
<tr><th scope="row">contact-us.html</th><td>contactus-text.txt</td><td>Repeated contact entries</td></tr>
<tr><th scope="row">events.html</th><td>festivals.html<br>seminars.csv</td><td>Copy one table and import another</td></tr></tbody></table>'''
blocks['@seminar-example'] = '''<table class="versions"><caption>Saturday seminars</caption>
<thead><tr><th scope="col">Time</th><th scope="col">Topic</th></tr></thead>
<tbody><tr><td>10 a.m.</td><td>River history</td></tr></tbody></table>'''

icons={'folder':'<path d="M2 6q0-2 2-2h6l3 3h7q2 0 2 2v10H2Z" fill="#ffcf70" stroke="#a36713"/><path d="M2 10h20" stroke="#a36713"/>','file':'<path d="M5 2h9l5 5v15H5Z" fill="#eff6fd" stroke="#436487"/><path d="M14 2v6h5M8 12h8M8 16h6" stroke="#436487"/>','repo':'<rect x="4" y="2" width="16" height="20" rx="3" fill="#711452"/><path d="M8 3v14m-3 1h14M12 6h5m-5 4h5" stroke="white"/>','zip':'<path d="M4 2h12l4 4v16H4Z" stroke="#675578" fill="#efe8f6"/><path d="M11 2v12" stroke="#675578" stroke-width="3" stroke-dasharray="2 1"/><rect x="9" y="14" width="4" height="4" stroke="#675578" fill="white"/>'}
def icon(k):return f'<svg aria-hidden="true" width="25" height="25" viewBox="0 0 24 24" stroke-width="1.4" stroke-linejoin="round">{icons[k]}</svg>'
def row(k,n,note='',kids='',hi=''):
 t=f'<span class="line">{icon(k)}<b>{n}</b><span>{note}</span></span>'
 return (f'<details open class="node {hi}"><summary>{t}</summary><div class="kids">{kids}</div></details>' if kids else f'<div class="leaf {hi}">{t}</div>')
tree=row('folder','dreamweaver_2022_cib','Extracted textbook folder',
    row('folder','lesson01','Site root for Lesson 1',
        row('folder','images','Default Images Folder')+
        row('file','index.html','Example home page','', 'target')+
        row('file','favorite-styles.css','Page styles')+
        '<div class="more">Other lesson files omitted</div>')+
    row('folder','lesson02','Site root for Lesson 2')+
    '<div class="more">Lessons 03–11 omitted</div>'+row('folder','lesson12','Site root for Lesson 12'))
blocks['@map']=f'''<figure class="map"><figcaption>Find your first page <span>Folder map</span></figcaption><div class="legend">{''.join('<span>'+icon(k)+t+'</span>' for k,t in zip(['folder','file','zip'],['Folder','File','ZIP archive']))}</div><div class="tree">{tree}</div><div class="hint">Select a chevron to close or reopen a folder. This map is an example. It will never change your files.</div></figure>'''
blocks['@extract']=f'''<div class="extract"><div>{icon('zip')}<span>Download<b>dreamweaver_2022_cib.zip</b></span></div><strong>→</strong><div>{icon('folder')}<span>Extract<b>dreamweaver_2022_cib</b></span></div></div>'''
route = [('part0','Before You Begin','You’re here. Learn how to use the book and the companion together.'),
         ('part1','Getting Started','Install Dreamweaver, download the files and set up your first site.'),
         ('part2','Lesson Guides','Open the guide with the same number as the lesson in your book.'),
         ('part4','Term Project','Build your own portfolio in three phases. Check each rubric before you begin.')]
routine = [
    ('M5 3h14v18H5zM9 8h6M9 12h6M9 16h3', 'Read the Companion', 'Open the matching lesson guide. Look for changes before you begin the exercises.'),
    ('M12 6Q7 3 2 5v14q5-2 10 1 5-3 10-1V5q-5-2-10 1v14', 'Follow the Textbook', 'Keep the guide beside the book. Follow the exercises in order and apply the changes you found.'),
    ('M3 8l9-4 9 4-9 4zM3 8l-2 4 9 4 2-4 2 4 9-4-2-4M3 14v4l9 4 9-4v-4M12 15v7', 'Explore Unpacked', 'When the guide directs you to an Unpacked box, open it for help or replacement steps. Then return to the lesson.'),
    ('M4 12l5 5L20 6', 'Lesson Completion Checklist', 'Verify your work, then follow What to Submit at the end of the guide.')]
blocks['@routine'] = '<ol class="reading-route">' + ''.join(
    f'<li><strong><svg aria-hidden="true" width="21" height="21" viewBox="0 0 24 24" fill="none" stroke="#771155" stroke-width="1.7" stroke-linejoin="round" stroke-linecap="round" style="vertical-align:middle;margin-right:8px"><path d="{path}"/></svg>{label}</strong><span>{hint}</span></li>'
    for path,label,hint in routine) + '</ol>'
blocks['@route']='<ol class="reading-route">'+''.join(f'<li><a href="#{slug}">{name}</a><span>{hint}</span></li>' for slug,name,hint in route)+'</ol>'
blocks['@template-map'] = ('<figure class="map"><figcaption>One site per lesson</figcaption><div class="tree">'
    + ''.join(row('folder',name,'Site root',row('folder','Templates','Templates for this site',row('file','*.dwt','Template files'))+row('file','*.html','Pages in this site')) for name in ('lesson07','lesson08'))
    + '</div><div class="hint">The asterisk stands for a filename. Keep the names from the book.</div></figure>')
blocks['@portfolio']='<figure class="map"><figcaption>Portfolio files</figcaption><div class="tree">'+row('repo','portfolio','Your repository on GitHub.com',row('file','index.html','Published home page')+row('file','about.html','About page')+row('file','showcase.html','Showcase page')+row('file','contact.html','Contact page')+row('folder','css','Example style folder')+row('folder','images','Example image folder')+'<div class="more">Keep the folder names you used locally.</div>')+'</div></figure>'
def movie(file,title,duration,steps):
    jumps=''.join(f'<button type="button" data-time="{t}">{t//60}:{t%60:02} · {s}</button>' for t,s in steps)
    return f"""<details class="watch"><summary>▶　{title} · {duration}</summary>
    <video controls playsinline preload="none" aria-label="{title}" src="{file}.mp4"><track kind="captions" label="English" srclang="en" src="{file}.vtt"></video>
    <div>Illustrated walkthrough · English audio and captions<div class="jump">{jumps}</div>
    <a href="{file}.mp4">Open video separately</a></div></details>"""
blocks['@install']=movie('install-dreamweaver','Install Dreamweaver','1:41',[(0,'Check your computer'),(14,'Installer'),(33,'Adobe account'),(51,'Install'),(67,'Access issues'),(85,'Verify')])
def inline(text):
    text = html.escape(text)
    return re.sub(r'\[([^\]]+)\]\(((?:#|https://)[^)]*)\)',r'<a href="\2">\1</a>',text)

topics = {}
for row in read('supplements.txt').splitlines():
    key, filename, title = row.split('|')
    topics[key] = (filename, title)
placed = set()
def submission_notes(lines, page):
    tags = {page, 'all'}
    if page in ('proposal','lesson5'):
        tags.add('pdf')
    elif page == 'implementation':
        tags.add('zip')
    elif page.startswith('lesson') and page != 'lesson11':
        tags.update(('lesson-zip','zip'))
    visible = True
    for line in lines:
        if line.startswith('@only '):
            visible = page == 'how-to' or line.split()[1] in tags
        elif visible:
            yield line

def unpack(key, page):
    if key in guides:
        title,body = guides[key]
        attr = 'data-guide="'+key+'"'
        content = format_body(submission_notes(body, page) if key=="workspace" else body, page)
    else:
        filename,title = topics[key]
        attr = 'data-url="unpacked/'+filename+'.html"'
        content = ""
    anchor = '' if key in placed else f'id="{key}"'
    placed.add(key)
    return f'''<details class="unpack" {anchor} {attr}>
    <summary><svg aria-hidden="true" viewBox="0 0 32 32" width="28" height="28" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><path d="M5 10 16 5l11 5-11 5zM5 10l-4 5 11 5 4-5 4 5 11-5-4-5M5 17v7l11 5 11-5v-7M16 15v14"/></svg><span>Unpacked</span><b>{html.escape(title)}</b></summary>
    <div class="inside" aria-live="polite">{content}</div></details>'''

import csv

def rubric(n):
    with (root/'rubrics'/f'phase-{n}.csv').open(encoding='utf-8', newline='') as f:
        header,*rows = csv.reader(f)
    levels = ['Exemplary','Proficient','Developing','No Evidence']
    assert len(rows)==[10,5,5][n-1]
    total = 0
    out = ['<p>Choose one rating per criterion and add the points. If your instructor provides a different rubric, use that version.</p>',
           f'<table class="rubric" role="table"><caption>Phase {n} · 100 points</caption><thead><tr>',
           ''.join(f'<th scope="col">{v}</th>' for v in ['Criterion',*levels]),'</tr></thead><tbody>']
    for row in rows:
        assert len(row)==len(header)==16 and row[0]==f'Phase {n}' and row[4::3]==levels
        scores=list(map(float,row[6::3]))
        assert scores[0]>scores[1]>scores[2]>scores[3]==0 and all(row[5::3])
        total += scores[0]
        label=re.sub(r' [(]\d+[)]$', '',row[1])
        out.append(f'<tr><th scope="row">{html.escape(label)}<span>{scores[0]:g} points</span></th>')
        for name,pts,desc in zip(levels,scores,row[5::3],strict=True):
            out.append(f'<td><b><span aria-hidden="true">{name} · </span>{pts:g} pts</b>{html.escape(desc)}</td>')
        out.append('</tr>')
    assert total==100
    return ''.join(out)+'</tbody></table>'

for n in (1,2,3):
    blocks[f'@rubric{n}']=rubric(n)

def format_body(lines, page):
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
        elif line.startswith(('@unpack ', '@guide ')):
            result += [unpack(line.split()[1], page)]
        elif line.startswith('code | '):
            result.append('<pre><code>'+html.escape(line[7:].replace(' | ', chr(10)))+'</code></pre>')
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
sections = sections.copy()
_, titles = sections.pop()
guides = {}
for title, block in zip(titles, read("reference.txt").strip().split("\n---\n"), strict=True):
    key,*body = block.splitlines()
    guides[key] = (title, [line.replace("## ", "### ", 1) if line.startswith("## ") else line for line in body])
for name in ['front','lessons','project']:
    entries.extend(block.splitlines() for block in read(name+'.txt').strip().split('\n---\n'))
ids = [item[0] for item in entries]
assert len(set(ids)) == len(entries) == sum(len(items) for _,items in sections)
openers = {
    0: ("Welcome", "welcome", "A textbook beside a notebook with a sketch of a web page.",
        "If this is your first time opening Dreamweaver, you can start with a page that’s already built. The first lesson gives you a chance to look around, switch views, and see how the same page looks in different parts of the program.",
        "Keep <i>Adobe Dreamweaver Classroom in a Book</i> open as you work. When you reach a new lesson, open the matching guide here. If your screen looks different from the book, look for an <strong>Unpacked</strong> note before you retrace your steps."),
    1: ("Before Lesson 1", "start", "A laptop displaying a folder beside two paper folders.",
        "When you open Dreamweaver for the first time, where do you find the page shown in the book? The page comes with the book’s lesson files. Once you download and unzip them, you’ll see a separate folder for each lesson.",
        "Here you’ll check that Dreamweaver opens and show it where to find <code>lesson01</code>. When the Files panel shows the contents of that folder, you’re ready to explore a page someone has already built."),
    2: ("Lessons 1–12", "lessons", "A screen showing the code for a travel page alongside its seaside photo.",
        "A visitor spots a seaside town on a travel website. What happens when they select the photo? It might open a larger picture, take them to a tour description, or do nothing at all. As you work through the book, you’ll learn how the choices you make in Dreamweaver shape that experience.",
        "Open the guide that matches your lesson and keep the book beside you. Follow the book for the exercise. Use the guide to spot changes in the software, check your results, and see what to save before you move on."),
    4: ("From proposal to launch", "portfolio", "A photographer’s portfolio showing the same mountain scene on a phone and a tablet.",
        "You have three photographs and room for one at the top of your portfolio. Which one would you choose? Think about who will visit the site and what you want them to learn about your work from that first image.",
        "Choose examples of your own work and sketch how visitors will move through four pages. You’ll build and test the site on your computer, then publish it with GitHub Pages. Try opening the live site on a phone. Can a visitor find your strongest example and tell what you contributed?"),
}
def review_sheet(lines):
    paths = [
        'M3 4h18v16H3z M3 9h18 M9 9v11 M6 6.5h1',
        'M3 4h18v16H3z M3 17l6-6 4 4 3-3 5 5 M16 8a1.5 1.5 0 1 0 .01 0',
        'M3 7h9m4 0h5M3 17h4m4 0h10M16 7a2 2 0 1 1-4 0 2 2 0 1 1 4 0M11 17a2 2 0 1 1-4 0 2 2 0 1 1 4 0',
        'M12 2l9 4v6q-1 6-9 10-8-4-9-10V6z M8 12l3 3 5-6'
    ]
    groups = []
    for line in lines:
        if line.startswith('## '):
            groups.append((line[3:], []))
        else:
            assert line.startswith('[] ')
            title,detail = line[3:].split(' | ')
            groups[-1][1].append(f'<li><label><input type="checkbox" autocomplete="off"><span><strong>{inline(title)}</strong>{inline(detail)}</span></label></li>')
    total=sum(len(items) for _,items in groups)
    assert total==14
    parts=[f'<div class="review-progress"><div><strong>Portfolio review</strong><output aria-live="polite">0 of {total} checked</output></div><progress aria-label="Portfolio review" max="{total}" value="0"></progress><p>Checkmarks clear when you refresh or leave this page.</p></div>']
    for path,(title,items) in zip(paths,groups,strict=True):
        icon=f'<svg width="23" height="23" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{path}"/></svg>'
        parts.append(f'<section class="review-group"><h2>{icon}{inline(title)}</h2><ul class="tasks">{"".join(items)}</ul></section>')
    parts.append('<div class="review-end"><h2>What counts as evidence?</h2><p>Give the filename and section for each item. For example, “showcase.html, second project, Design Steps list.” For a test, describe what you tried and what happened.</p><a href="#launch">Review Phase 3 submission instructions →</a></div>')
    return ''.join(parts)

side = '<h2 style="margin:4px 10px 18px;font-size:16px;line-height:1.4;color:var(--ink)">Table of Contents</h2>'
pages = ''

k = 0
for i,(title,items) in zip([0,1,2,4],sections):
    heading = f'<a href="#part{i}">{title}</a>'
    side += f'<section class="sidebar-unit"><h2>{heading}</h2><ul>'
    kicker,art,alt,first,second = openers[i]
    pages += (f'<article class="guide opener" tabindex="-1" id="part{i}"><small>{kicker}</small><h1>{title}</h1>'
              f'<figure style="margin:1.2em 0"><img src="{art}.webp" width="881" height="437" style="display:block;width:100%;height:auto" alt="{alt}"></figure>'
              f'<p>{first}</p><p>{second}</p><nav class="steps"><a href="#{ids[k-1] if k else "cover"}">Previous</a><a href="#{ids[k]}">Next</a></nav></article>')
    for j,item in enumerate(items,1):
        key,*body = entries[k]
        if key == "checklist":
            blocks['@checklist'] = review_sheet(body[1:])
            body = [body[0], '@checklist']
        label = {2:f'Lesson {j} — ',}.get(i,'')
        link = f'<li><a href="#{key}"><b>{label}</b>{item}</a></li>'
        side += link
        prev = ids[k-1] if k else 'cover'
        nxt = ids[k+1] if k+1<len(ids) else 'cover'
        if j == 1:
            prev = f'part{i}'
        if j == len(items):
            nxt = {0:'part1',1:'part2',2:'part4'}.get(i,nxt)
        steps = f'<nav class="steps"><a href="#{prev}">Previous</a><a href="#{nxt}">{"Next" if nxt!="cover" else "Cover"}</a></nav>'
        pages += f'<article class="guide" tabindex="-1" id="{key}" data-page="{k+3+list(openers).index(i)}"><small>{title}</small><h1>{label}{item}</h1>{format_body(body,key)}{steps}</article>'
        k += 1
    side += '</ul></section>'
for slug in ('proposal','implementation','launch'):
    article=pages.split('id="'+slug+'"',1)[1].split('</article>',1)[0]
    assert article.count('class="rubric"')==1
    assert re.findall('<h2>(.*?)</h2>',article)==['Project Overview','Project Requirements','Instructions','Submission Checklist','Evaluation Rubric','What to Submit']
assert placed == set(topics) | set(guides)
script = """
const panel=document.querySelector('.contents-panel'), small=matchMedia('(max-width:900px)');
function size(){panel.open=!small.matches}
size();small.addEventListener('change',size);
panel.addEventListener('click',e=>{if(small.matches&&e.target.closest('a'))panel.open=false});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&small.matches&&panel.open){panel.open=false;panel.querySelector('summary').focus()}});
function highlight(){for(const a of panel.querySelectorAll('a')){if(a.hash==='#'+pane.querySelector(':scope > :not(.inactive)').id)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current')}}
const pane=document.querySelector('main'),bookTitle=document.title;
document.querySelector('.skip-link').addEventListener('click',e=>{
    e.preventDefault();
    pane.focus();
});
const onlineRoot='https://lessonsunpacked.github.io/dreamweaver/';
for(const box of pane.querySelectorAll('.unpack[data-url]')){
    let controller;
    const inside=box.querySelector('.inside');
    const source=new URL(box.dataset.url,location.protocol==='file:'?onlineRoot:location.href);
    box.addEventListener('toggle',async()=>{
        controller?.abort();
        if(!box.open)return;
        controller=new AbortController();
        const signal=controller.signal;
        const prior=[...inside.querySelectorAll('input')].map(el=>el.checked);
        const oldText=inside.textContent;
        inside.textContent='Opening Unpacked…';
        try{
            const response=await fetch(source,{signal,cache:'no-cache'});
            if(!response.ok)throw Error();
            const doc=new DOMParser().parseFromString(await response.text(),'text/html');
            const article=doc.querySelector('article');
            if(!article||signal.aborted)throw Error();
            for(const a of article.querySelectorAll('a[href]')){
                const href=a.getAttribute('href');
                a.href=href.startsWith('../#')?href.slice(3):new URL(href,source).href;
            }
            inside.replaceChildren(...article.childNodes);
            if(oldText===inside.textContent)inside.querySelectorAll('input').forEach((el,i)=>el.checked=!!prior[i]);
        }catch(error){
            if(signal.aborted)return;
            const a=document.createElement('a');
            a.href=source.href;a.textContent='Open the topic separately';
            inside.replaceChildren('Unable to load this topic. Check your connection and reopen this box, or ',a,'.');
        }
    });
}
for(const panel of pane.querySelectorAll('.watch')){
    const movie=panel.querySelector('video');
    panel.addEventListener('toggle',()=>{if(!panel.open)movie.pause()});
    for(const jump of panel.querySelectorAll('button')){
        jump.addEventListener('click',()=>{
            movie.currentTime=Number(jump.dataset.time);
            movie.play().catch(()=>movie.focus());
        });
    }
}
const review=pane.querySelector('#checklist');
const meter=review.querySelector('progress');
function syncReview(){
    meter.value=review.querySelectorAll('.tasks input:checked').length;
    review.querySelector('output').textContent=meter.value+' of '+meter.max+' checked';
}
review.addEventListener('change',syncReview);
function resetPractice(){
    for(const panel of pane.querySelectorAll('.watch[open]')){
        panel.querySelector('video').pause();
        panel.open=false;
    }
    for(const box of pane.querySelectorAll('.unpack[open]'))box.open=false;
    for(const box of pane.querySelectorAll('.tasks input:checked')) box.checked=false;
    syncReview();
    for(const answer of pane.querySelectorAll('.answer[open]')) answer.open=false;
}
addEventListener('pageshow',resetPractice);
function openPage(){
    const id=location.hash.slice(1);
    const target=document.getElementById(({part5:'how-to',part3:'part0',toc:'part0',evaluation:'overview',templates:'lesson7'})[id]||id);
    const page=target?.closest('main > *') || document.getElementById('cover');
    if(page.classList.contains('inactive'))resetPractice();
    for(const el of pane.children)el.classList.toggle('inactive',el!==page);
    document.title=page.id==='cover'?bookTitle:page.querySelector('h1').textContent+' | Dreamweaver Companion';
    highlight();
    if(target?.matches('.unpack')){
        target.open=true;
        target.scrollIntoView({behavior:'instant'});
        target.querySelector('summary').focus({preventScroll:true});
        return;
    }
    window.scrollTo({top:0,behavior:'instant'});
    if(location.hash){page.tabIndex=-1;page.focus({preventScroll:true})}
}
addEventListener('hashchange',openPage);
document.addEventListener('click',e=>{
    const a=e.target.closest('a[href^="#"]');
    if(a && a.hash===location.hash && !e.ctrlKey && !e.metaKey){
        e.preventDefault();
        openPage();
    }
});
openPage();
"""
doc = read('layout.html')
for key,value in dict(style=read('reader.css'),sidebar=side,pages=pages,art=png('cover-art.png'),logo=png('lu.png'),script=script).items():
    doc = doc.replace('{{'+key+'}}',value)
assert set(re.findall('href="#([^"]+)"',doc)) <= set(re.findall(' id="([^"]+)"',doc))
# Catch broken lesson handoffs before publishing.
anchors = re.findall(r' id="([^"]+)"',doc)
assert len(anchors) == len(set(anchors))
articles = re.findall(r'<article [^>]*id="([^"]+)"[^>]*>(.*?)</article>',doc,re.S)
assert len(articles) == len(ids) + len(openers)
for position,(slug,body) in enumerate(articles):
    assert f'href="#{slug}"' in side
    before = articles[position-1][0] if position else "cover"
    after = articles[position+1][0] if position+1<len(articles) else "cover"
    assert re.findall('href="#([^"]+)"',body.split('<nav class="steps">')[-1]) == [before,after]
    if slug.startswith("lesson"):
        assert all(f'<h2>{label}</h2>' in body for label in ("Before You Begin","Textbook Instructions","Lesson Completion Checklist","What to Submit"))
        assert re.findall(r"<h2>(.*?)</h2>", body)[-2:] == ["Lesson Completion Checklist", "What to Submit"]
        check, submit = body.split("<h2>Lesson Completion Checklist</h2>")[1].split("<h2>What to Submit</h2>")
        assert re.findall(r"<h3>(.*?)</h3>", check) == ["What You Should Know", "What You Should Be Able to Do", "Check Your Work"]
        assert check.count('<ul class="tasks">') == 3
        number = int(slug[6:])
        expected = ["1. Self-Report Quiz"] + (["2. Lesson Assignment"] if number >= 5 else [])
        assert re.findall(r"<h3>(.*?)</h3>", submit.split("<details")[0]) == expected
        assert f"Complete the Lesson {number} Self-Report Quiz in your course site using the Lesson Completion Checklist above." in submit
        if number in (5, 6, 7, 8, 9, 10, 12):
            ext = "pdf" if number == 5 else "zip"
            assert f"LastName_FirstName_L{number:02}.{ext}" in submit
        if number == 11:
            assert all(label in submit for label in ("Repository", "Live Website", "Verification"))
        assert f'lesson{int(slug[6:]):02}/' in body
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
            p.goto(target.as_uri()+'#extract')
            p.wait_for_selector('#extract[open]')
            for slug in ['materials','downloads','site']+['lesson'+str(i) for i in range(1,13)]:
                p.goto(target.as_uri()+'#'+slug)
                box = p.locator('#'+slug+' input').first
                box.check()
                assert box.is_checked()
                p.reload()
                assert not box.is_checked()
                box.check()
                p.goto(target.as_uri()+'#cover')
                p.go_back()
                p.wait_for_selector('#'+slug+':visible')
                assert not box.is_checked()
            for slug in ids+[f'part{i}' for i in openers]+['cover']:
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
