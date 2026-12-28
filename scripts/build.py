from pathlib import Path
from html import escape
import json,sys
ROOT=Path(__file__).resolve().parents[1]
DOCS=ROOT/'docs'
BASE='https://noktohq.github.io'
GITHUB='https://github.com/noktohq'
CTA='Fortell meg hva du vil automatisere'
def kontakt(k): return 'https://nokto.no/kontakt/?fra=github-portal-'+k+'#kontaktForm'
P=json.loads((ROOT/'projects.json').read_text(encoding='utf-8-sig'))
BY={p['slug']:p for p in P}
def e(s): return escape(str(s),quote=True)
def url(p): return '/projects/'+p['slug']+'/'
def repo(p): return GITHUB+'/'+p['slug']
def image(p): return '/assets/'+p['image']+'.png'
def link(h,t,cls=''): return '<a href="'+e(h)+'"'+(' class="'+e(cls)+'"' if cls else '')+'>'+e(t)+'</a>'
def chips(p): return '<div class="chips">'+''.join('<span class="chip">'+e(t)+'</span>' for t in p['tech'])+'</div>'
def layout(title,desc,path,img,body):
    return f'''<!doctype html>
<html lang="nb">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{BASE}{e(path)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="NOKTO">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{BASE}{e(path)}">
<meta property="og:image" content="{BASE}{e(img)}">
<meta property="og:image:type" content="image/png">
<meta property="og:image:width" content="1280">
<meta property="og:image:height" content="640">
<meta property="og:image:alt" content="{e(title)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{BASE}{e(img)}">
<link rel="stylesheet" href="/assets/site.css">
<link rel="icon" href="/assets/nokto-logo.svg" type="image/svg+xml">
</head>
<body>
<a class="skip" href="#main">Hopp til innhold</a>
<header><div class="wrap top"><a class="brand" href="/" aria-label="NOKTO prosjektportal"><img src="/assets/nokto-logo.svg" width="760" height="180" alt="NOKTO"></a><nav aria-label="Hovedmeny">{link('/','Prosjekter')}{link(GITHUB,'GitHub')}{link(kontakt('meny'),'Kontakt')}</nav></div></header>
<main id="main" class="wrap">{body}</main>
<footer><div class="wrap footer"><span>Edin Nokto · Founder | Systems Architect &amp; AI Engineer</span><span>{link('https://nokto.no','nokto.no')} · {link(GITHUB,'GitHub')}</span></div></footer>
</body>
</html>
'''
def root_page():
    cards=''
    for category in dict.fromkeys(p['category'] for p in P):
        cards+='<h3 class="category">'+e(category)+'</h3><div class="grid">'
        for p in P:
            if p['category']!=category: continue
            cards+=f'''<a class="card card-link" href="{url(p)}"><span class="eyebrow">{e(p['category'])}</span><h3>{e(p['name'])}</h3><p>{e(p['headline'])}</p>{chips(p)}<span class="arrow">Se prosjektet &rarr;</span></a>'''
        cards+='</div>'
    body=f'''<section class="hero"><div class="eyebrow">EDIN NOKTO / SYSTEMARKITEKT OG AI-INGENIØR</div><h1>Jeg bygger systemene som fjerner manuelt arbeid.</h1><p class="lede">Programvare, AI-agenter og integrasjoner for bedrifter. Her er åtte åpne kodeprosjekter. Se hva de løser, og hva som faktisk er testet.</p><div class="actions">{link(kontakt('topp'),CTA,'button primary')}{link('#prosjekter','Se prosjektene','button')}</div><div class="meta">8 prosjekter · MIT-lisenser · Offentlig kildekode</div></section>
<section class="section" id="prosjekter"><div class="eyebrow">PROSJEKTER</div><h2>Fra kode til praktisk verdi.</h2>{cards}</section>
<section class="section"><div class="split"><div><h2>Kontroll i kode.</h2><p class="lede">Validering, avgrensede rettigheter, testbarhet og menneskelig godkjenning der handlinger får konsekvenser. Se hvert prosjekt for dets faktiske begrensninger.</p></div><div class="card"><h3>Dokumentert arbeid</h3><p>Hver prosjektside viser til kildekoden, MIT-lisensen og datert CI-bevis. Teststatus er et øyeblikksbilde, ikke en garanti for fremtidig drift.</p>{link(GITHUB,'Se alle offentlige repoer')}</div></div></section>
<section class="section"><h2>Hva gjør dere fortsatt for hånd?</h2><p class="lede">Svar innen én virkedag. Fast pris før oppstart. Du snakker direkte med den som bygger.</p>{link(kontakt('slutt'),CTA,'button primary')}</section>'''
    return layout('Edin Nokto | Systemarkitekt og AI-ingeniør','Jeg bygger programvare, AI-agenter og integrasjoner som automatiserer arbeidet i bedrifter. Se koden og testene.','/','/assets/portal.png',body)
def detail_page(p):
    steps=''.join(f'<article class="step"><span class="number">{i:02d} / 04</span><p>{e(s)}</p></article>' for i,s in enumerate(p['steps'],1))
    related=BY[p['related']]
    ci=repo(p)+'/actions/runs/'+p['ci']
    extra=link('https://noktohq.github.io/nokto-agent-orchestrator/','Teknisk prosjektside','button') if p['slug']=='nokto-agent-orchestrator' else ''
    body=f'''{link('/','← Alle prosjekter','back')}<section class="hero"><div class="eyebrow">{e(p['name'])} / {e(p['category'])}</div><h1>{e(p['headline'])}</h1><p class="lede">{e(p['intro'])}</p><div class="actions">{link(repo(p),'Se kildekoden','button primary')}{link(p['detail'],p['detailLabel'],'button')}{extra}</div>{chips(p)}<div class="meta">MIT · {link(repo(p)+'/blob/main/LICENSE','Lisens')}</div></section>
<section class="section"><div class="eyebrow">I PRAKSIS</div><h2>Dette løser prosjektet.</h2><p class="lede">{e(p['example'])}</p></section>
<section class="section"><div class="eyebrow">ARBEIDSFLYT</div><h2>Fire steg.</h2><div class="grid">{steps}</div></section>
<section class="section"><div class="eyebrow">VERIFIKASJON</div><h2>Dokumenterte kontroller.</h2><div class="split"><div class="card"><p class="ok">CI BESTÅTT · {e(p['date'])}</p><h3>{e(p['result'])}</h3><p>Datert CI-kjøring, ikke en ny live integrasjonstest.</p>{link(ci,'Se GitHub Actions-resultatet')}</div><div class="boundary"><h3>Viktige begrensninger</h3><p>{e(p['limits'])}</p></div></div></section>
<section class="section"><div class="eyebrow">KOM I GANG</div><h2>Prøv kildekoden.</h2><p>Følg prosjektets README for avhengigheter, oppsett og konfigurasjon. Eksempelkommando fra dokumentasjonen:</p><pre><code>{e(p['command'])}</code></pre><div class="actions">{link(repo(p)+'#readme','Les dokumentasjonen','button primary')}{link(repo(p)+'/issues','Feil og forslag','button')}</div></section>
<section class="section"><div class="split"><div><h2>Relatert prosjekt</h2>{link(url(related),related['name'])}<p>{e(related['headline'])}</p></div><div class="card"><h3>Trenger bedriften din dette?</h3><p>Svar innen én virkedag. Fast pris før oppstart.</p>{link(kontakt(p['image']),CTA,'button primary')}</div></div></section>'''
    return layout(p['name']+' | NOKTO',p['intro'],url(p),image(p),body)
pages={DOCS/'index.html':root_page()}
pages.update({DOCS/'projects'/p['slug']/'index.html':detail_page(p) for p in P})
if '--check' in sys.argv:
    bad=[str(path.relative_to(ROOT)) for path,content in pages.items() if not path.exists() or path.read_text(encoding='utf-8')!=content]
    if bad: raise SystemExit('Out of date: '+', '.join(bad))
else:
    for path,content in pages.items():
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_text(content,encoding='utf-8',newline='\n')
print(f'{len(pages)} pages {"verified" if "--check" in sys.argv else "built"}')
