# Builds issue.html (8 pages at 8.5x11in with 0.125in bleed) and index.html (viewer)
Q1="""What do you keep that you no longer need?|Keys. We have sold four houses since my grandfather died and I still have a key to every one of them. None of them would open anything now. I keep them in a dish by the door, and every visitor thinks they are for guests.
And the keys were his?|He labelled them. That is the part I cannot throw away. Small paper tags, brown ink, the name of the house and then one word. The one for the lake house just says <i>quiet</i>.
Did he ever explain the words?|Never. I asked my mother and she had not noticed them. So for thirty years there was a small piece of writing hanging in the hall and nobody had read it.
Did you ask anybody else?|I wrote to the people who own the lake house now. I expected no answer. They sent back a photograph of the hall with the hook still in the wall, and on the back somebody had written that they liked knowing what it was for. They had hung a dog lead on it.
Which key would you save in a fire?|The smallest one, and I could not tell you what it opened. My brother says it was a tea caddy. My aunt says it was a clock. I have decided not to find out, because at the moment it opens both.
What would you write on the tag for this place?|I have thought about that more than I should. I think I would write <i>unfinished</i>. We keep starting things here. There is a wall outside that my brother has been building since the spring we both turned forty.
Does that bother you?|It used to. I wanted to hand over something complete. Now I think a complete thing is harder to inherit. There is nothing left for anybody to do.
Who taught you that?|A stonemason. He came to look at the wall and I apologised for it. He said a finished wall is only waiting to fall down, and an unfinished one is still being looked after.
Did you believe him?|Not that day. I thought he was being kind about the invoice. But he came back every October for six years, and he always moved one stone and never said which. We still walk along it trying to guess.
Is that a kind of ownership?|I think it is the only kind I trust. You own the thing you go and look at. We have papers for land I have never once stood on, and I could not describe it to you.
How do your children see it?|They fight over who gets to place the next stone. I did not plan that. I would like to say that I did.
What do you tell them about the money?|Less than they ask and more than I was told. I was told nothing, and then one day I was told everything, in an office, by a man I had never met. I would not do that to anyone.
What will you hand them first?|The dish. Not the keys, only the dish. They can decide what goes in it."""
def qa(a,b,cap=False):
    o=''
    for i,l in enumerate(Q1.split('\n')[a:b]):
        q,t=l.split('|'); o+=f'<p class="q">{q}</p><p class="a{" cap" if cap and i==0 else ""}">{t}</p>'
    return o
def leaf(n,side,html,cls='',folio=True):
    f=f'<div class="folio">{"<b>%d</b><span>The Long Table</span>"%n if side=="l" else "<span>Sample issue</span><b>%d</b>"%n}</div>' if folio else ''
    return f'<section class="page {side} {cls}"><div class="grid" aria-hidden="true">{"<i></i>"*6}</div><div class="in">{html}{f}</div></section>'
keys='''<svg viewBox="0 0 400 520" aria-label="Drawing of four keys on hooks, each with a paper tag">'''+''.join(f'''<g transform="translate({x} {y}) rotate({r} 0 0)"><path d="M0-30v30" stroke="#1d2a24" stroke-width="1.5"/><circle cx="0" cy="24" r="{c}" fill="none" stroke="#1d2a24" stroke-width="9"/><path d="M0 {24+c}v{l}m0 -6h20v-15M0 {24+c+l-34}h15" fill="none" stroke="#1d2a24" stroke-width="9"/><path d="M{-c-6} 30l-26 46" stroke="#1d2a24" stroke-width="1"/><g transform="translate({-c-34} 78) rotate({-r-4})"><path d="M-17 8L-8-4H8l9 12v56h-34z" fill="#EDE6D3" stroke="#1d2a24"/><path d="M-9 26H9M-9 36H5M-9 46H8" stroke="#1d2a24" stroke-width="1.4"/></g></g>''' for x,y,r,c,l in((112,70,3,22,120),(212,50,-2,26,170),(312,88,4,19,105),(262,300,-3,23,130)))+'</svg>'
import random
random.seed(4);wall='<svg viewBox="0 0 700 330" aria-label="Drawing of an unfinished dry stone wall">'
y=330
for row in range(7):
    x=0;h=random.randint(36,46);end=700-row*88-random.randint(0,30)
    while x<end:
        w=random.randint(52,112);w=min(w,max(end-x,30));j=lambda:random.randint(-3,3)
        wall+=f'<path d="M{x+4} {y-6+j()}L{x+6+j()} {y-h+j()}Q{x+w/2} {y-h-4+j()} {x+w-5} {y-h+3+j()}L{x+w-3} {y-7+j()}Q{x+w/2} {y-1} {x+4} {y-6}z" fill="{random.choice(["#1d2a24","#33443b","#52635a","#8b9788"])}"/>';x+=w
    y-=h
wall+='<path d="M470 40l44-22 40 10 6 30-40 18-44-8z" fill="#A63A22"/><path d="M515 86v30M500 104l15 14 15-14" fill="none" stroke="#A63A22" stroke-width="2"/></svg>'
P=[]
P.append(leaf(1,'r','''<div class="mast">The Long Table</div><div class="cov">'''+keys+'''</div><h1>What we keep,<br>and what we<br>hand over</h1><p class="covl">Two long conversations about time, family and the things that outlast a plan.</p>''','cover',False))
P.append(leaf(2,'l','''<div class="blank"><p>Set in Newsreader, on a six-column grid.</p><p>Sixteen pages, saddle-stitched, 8.5 by 11 inches, with an eighth of an inch of bleed on every side.</p><p>Placeholder text throughout. Your interviews, masthead, colours and typefaces would replace everything you see here.</p></div>'''))
P.append(leaf(3,'r','''<h2 class="ct">In this issue</h2><ol class="toc"><li><b>4</b><div><h3>From the editor</h3><p>On asking slower questions</p></div></li><li><b>5</b><div><h3>The dish by the door</h3><p>A conversation about keys, walls and what to tell the children</p></div></li><li><b>10</b><div><h3>Nobody wrote it down</h3><p>A second conversation, on memory as an asset</p></div></li><li><b>14</b><div><h3>Back pages</h3><p>Three books, one letter and a recipe that serves twelve</p></div></li></ol>'''))
P.append(leaf(4,'l','''<div class="ed"><h2>From the<br>editor</h2><div class="tx"><p class="a cap">A screen is a good place to find something out and a poor place to think about it. This issue is an attempt to do the second thing. It has two conversations in it, and neither of them is in a hurry.</p><p class="a in1">We asked each person the same opening question, then stopped using our notes. What came back was not advice. It was closer to an inventory: keys, a wall, a recipe, a letter that arrived eleven years late.</p><p class="a in1">You can read this in one sitting. We hope you will leave it on a table instead, where somebody else can find it.</p><p class="sig">The editor</p></div></div>'''))
P.append(leaf(5,'r','''<div class="op"><p class="kick">First conversation</p><h2>The dish<br>by the door</h2><p class="stand">She has the keys to four houses her family no longer owns. We asked why, and stayed for the afternoon.</p></div>''','ink',True))
P.append(leaf(6,'l','<div class="wall">'+wall+'</div><div class="cols low">'+qa(0,6,True)+'</div>'))
P.append(leaf(7,'r','<div class="pull"><p>A complete thing is harder to inherit. There is nothing left for anybody to do.</p></div><div class="cols low">'+qa(6,13)+'</div>'))
P.append(leaf(14,"l",'''<div class="bk"><h2>Back pages</h2><div class="b3"><div><h3>Read</h3><p>Three books our readers sent to someone else after finishing them, and what they wrote inside the cover.</p></div><div><h3>Letter</h3><p>One letter, printed whole. We correct the spelling only when the writer asks us to.</p></div><div><h3>Table</h3><p>A recipe that serves twelve, because eleven people is a meeting and twelve is a dinner.</p></div></div></div>''','last'))
CSS=''':root{--ink:#1d2a24;--paper:#F6F2E7;--red:#A63A22;--b:13pt}
.page{width:8.75in;height:11.25in;position:relative;background:var(--paper);color:var(--ink);font-family:Newsreader,Georgia,serif;font-size:10pt;line-height:var(--b);overflow:hidden;font-optical-sizing:auto;hyphens:auto}
.page *{margin:0;box-sizing:border-box}
.in{position:absolute;inset:.785in .885in .985in .885in}.page.l .in{left:.785in;right:.985in}.page.r .in{left:.985in;right:.785in}
.grid{position:absolute;inset:.785in .885in .985in;display:none;grid-template-columns:repeat(6,1fr);gap:.17in;z-index:3;background:repeating-linear-gradient(transparent 0 calc(var(--b) - .6px),rgba(0,120,190,.32) calc(var(--b) - .6px) var(--b))}.page.l .grid{left:.785in;right:.985in}.page.r .grid{left:.985in;right:.785in}.grid i{background:rgba(220,60,60,.11)}
.showgrid .grid{display:grid}
h1,h2,h3{font-weight:300;letter-spacing:-.022em}
.folio{position:absolute;left:0;right:0;bottom:-.5in;display:flex;gap:.17in;font-size:8.5pt}.r .folio{justify-content:flex-end}.folio b{font-weight:500}
.cover{background:#D9DFCF}.mast{font-size:59pt;line-height:1;letter-spacing:-.045em;font-weight:300}.cov{position:absolute;right:-.1in;top:1.05in;width:4.9in}.cov svg{width:100%}
.cover h1{position:absolute;left:0;bottom:1.05in;font-size:46pt;line-height:46pt}.covl{position:absolute;left:0;bottom:.1in;width:3.2in;font-size:11.5pt;line-height:15pt}
.blank{position:absolute;bottom:0;width:2.7in}.blank p+p{margin-top:var(--b)}
.ct{font-size:44pt;line-height:52pt;margin-bottom:1.5in}.toc{list-style:none;padding:0}.toc li{display:grid;grid-template-columns:1.05in 1fr;padding:.17in 0 .3in;align-items:baseline}.toc b{font-weight:300;font-size:30pt;color:var(--red)}.toc h3{font-size:22pt;line-height:26pt}.toc p{font-style:italic;font-size:11.5pt;line-height:var(--b);margin-top:4pt}
.ed h2{font-size:44pt;line-height:46pt}.ed .tx{position:absolute;right:0;bottom:0;width:4.05in;font-size:12.5pt}.ed .a{font-size:12.5pt;line-height:19.5pt}.in1{text-indent:1.4em}.sig{font-style:italic;margin-top:19.5pt;font-size:12.5pt}
.cap::first-letter{font-size:3.55em;float:left;line-height:.76;padding:.07em .07em 0 0;color:var(--red);font-weight:300}
.ink{background:var(--ink);color:#EFEADB}.op{position:absolute;inset:0}.op h2{font-size:72pt;line-height:68pt;margin-top:.12in;letter-spacing:-.04em}.kick{font-style:italic;font-size:13pt}.stand{position:absolute;right:0;bottom:0;width:3.3in;font-size:15pt;line-height:20pt}
.cols{position:absolute;inset:0;columns:2;column-gap:.17in;column-fill:auto;font-size:11pt;line-height:var(--b)}.cols .a,.cols .q{font-size:12.8pt;line-height:16.6pt}.cols .q{font-style:italic;color:var(--red);margin-top:9pt;break-after:avoid}.cols .q:first-child{margin-top:0}
.wall svg{width:100%;display:block}.low{top:3.95in}.pull{position:absolute;top:0;left:0;right:0}.pull p{font-size:35pt;line-height:39pt;font-weight:300;letter-spacing:-.025em;text-wrap:balance}
.bk h2{font-size:44pt;line-height:52pt}.b3{position:absolute;bottom:0;left:0;right:0;display:grid;grid-template-columns:repeat(3,1fr);gap:.17in}.b3 h3{font-size:22pt;line-height:26pt;margin-bottom:var(--b);color:var(--red)}.b3 p{font-size:11pt;line-height:16.25pt}
'''
open('issue.html','w').write('<!DOCTYPE html><html lang="en"><meta charset="utf-8"><title>The Long Table, print sample</title><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,300;0,6..72,400;0,6..72,500;1,6..72,300;1,6..72,400&display=swap"><style>@page{size:8.75in 11.25in;margin:0}body{margin:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}.page{break-after:page}'+CSS+'</style>'+''.join(P)+'</html>')
spreads=[('Cover',[0]),('Contents',[1,2]),('Opening',[3,4]),('Interview',[5,6]),('Back pages',[7])]
sp=''.join(f'<div class="spread{" one" if len(i)==1 else ""}" data-n="{n}">{"".join(P[k] for k in i)}</div>' for n,i in spreads)
open('index.html','w').write('''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>A quiet print issue: editorial layout sample by Tosco</title><meta name="description" content="Eight sample pages of a 16-page saddle-stitched magazine, with a reusable grid and a print-ready PDF."><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,300;0,6..72,400;0,6..72,500;1,6..72,300;1,6..72,400&display=swap"><style>html,body{background:#B9C2B2}'''+CSS+'''
body{margin:0;font-family:Newsreader,Georgia,serif;color:#1d2a24;min-height:100vh;display:flex;flex-direction:column}
header,footer{padding:22px clamp(18px,4vw,48px);display:flex;gap:12px 40px;justify-content:space-between;flex-wrap:wrap;align-items:baseline}header h1{font-size:30px;margin:0}header p{margin:0;font-size:18px;max-width:56ch}
#stage{flex:1;display:grid;place-items:center;overflow:hidden;position:relative}.spread{display:none;box-shadow:0 18px 50px rgba(20,35,25,.28);transform-origin:center;grid-area:1/1}.spread.on{display:flex;animation:t .45s}@keyframes t{from{opacity:0}}
.spread .page{margin:0;clip-path:inset(.125in);}.spread:not(.one) .l{margin-right:-.25in}
.spread{box-shadow:none;filter:drop-shadow(0 16px 26px rgba(20,35,25,.3))}
.ctl{display:flex;gap:8px;flex-wrap:wrap}button,.dl{font:500 17px Newsreader,Georgia,serif;color:#1d2a24;background:none;border:1px solid #1d2a24;border-radius:3px;padding:8px 15px;cursor:pointer;text-decoration:none}button[aria-pressed=true]{background:#1d2a24;color:#F6F2E7}button:focus-visible,a:focus-visible{outline:3px solid #A63A22;outline-offset:2px}
footer p{margin:0;font-size:16px;max-width:75ch}footer a{color:inherit}@media(prefers-reduced-motion:reduce){.spread.on{animation:none}}</style></head><body>
<header><div><h1>A quiet print issue</h1></div><p>Eight pages of a 16-page magazine, built on one reusable grid. Use the arrow keys, or turn the grid on to see how every page lines up.</p><div class="ctl"><span id="nav" class="ctl"></span><button id="g" type="button" aria-pressed="false">Show grid</button><a class="dl" href="issue-sample.pdf">Print PDF</a></div></header>
<main id="stage">'''+sp+'''</main>
<footer><p>Concept sample by Tosco, <a href="https://farmeth.github.io/">farmeth.github.io</a>. The Long Table is an imaginary magazine and the interview is invented placeholder text. The PDF has 8.5 by 11 inch pages with 0.125 inch bleed; it has not been to a printer yet.</p></footer>
<script>const S=[...document.querySelectorAll('.spread')],N=document.getElementById('nav'),st=document.getElementById('stage');let c=0;
S.forEach((s,i)=>{const b=document.createElement('button');b.type='button';b.textContent=s.dataset.n;b.onclick=()=>go(i);N.append(b)});
function fit(){const s=S[c],one=innerWidth<760&&!s.classList.contains('one');s.style.transform='none';s.style.margin='0';const w=s.offsetWidth,h=s.offsetHeight,k=Math.min((innerWidth-24)/w,Math.max(420,innerHeight-190)/h);s.style.transform=`scale(${k})`;s.style.margin=`${-(h-h*k)/2}px ${-(w-w*k)/2}px`;st.style.minHeight=h*k+20+'px'}
function go(i){c=(i+S.length)%S.length;S.forEach((s,j)=>s.classList.toggle('on',j==c));[...N.children].forEach((b,j)=>b.setAttribute('aria-pressed',j==c));fit()}
addEventListener('keydown',e=>{if(e.key=='ArrowRight')go(c+1);if(e.key=='ArrowLeft')go(c-1)});addEventListener('resize',fit);
document.getElementById('g').onclick=e=>e.target.setAttribute('aria-pressed',document.body.classList.toggle('showgrid'));
go(Math.max(0,Math.min(4,+new URLSearchParams(location.search).get('p')||0)));document.fonts.ready.then(fit)</script></body></html>''')
