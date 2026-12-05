from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse
import struct
root=Path(__file__).resolve().parents[1]/'docs'
base='https://noktohq.github.io'
class Page(HTMLParser):
    def __init__(self):
        super().__init__();self.links=[];self.meta={};self.ids=set();self.h1=0;self.lang=None
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='html':self.lang=a.get('lang')
        if tag=='h1':self.h1+=1
        if a.get('id'):self.ids.add(a['id'])
        if 'href' in a:self.links.append(a['href'])
        if 'src' in a:self.links.append(a['src'])
        if tag=='img':assert a.get('alt'), 'missing alt'
        if tag=='meta' and ('property' in a or 'name' in a):self.meta[a.get('property',a.get('name'))]=a.get('content')
        assert tag not in ('script','iframe','form'),f'unexpected active element: {tag}'
def local_path(url):
    u=urlparse(url);p=root/u.path.lstrip('/')
    return p/'index.html' if u.path.endswith('/') else p
pages=sorted(root.rglob('index.html'))
assert len(pages)==9,len(pages)
for f in pages:
    p=Page();p.feed(f.read_text(encoding='utf-8'));assert p.lang=='nb' and p.h1==1,f
    for a in p.links:
        if a.startswith('#'):assert a[1:] in p.ids,(f,a)
        elif a.startswith('/'):assert local_path(a).is_file(),(f,a)
        else:assert a.startswith('https://'),(f,a)
    for k in ('description','og:title','og:description','og:url','og:image','twitter:image'):
        assert p.meta.get(k),(f,k)
    assert p.meta['og:url'].startswith(base) and local_path(p.meta['og:url'])==f,(f,p.meta['og:url'])
    assert p.meta['twitter:image']==p.meta['og:image']
    b=local_path(p.meta['og:image']).read_bytes()
    assert b[:8]==b'\x89PNG\r\n\x1a\n' and struct.unpack('>II',b[16:24])==(1280,640),(f,p.meta['og:image'])
    print('PASS',f.relative_to(root))
print('PASS: 9 pages, internal links, headings, social metadata and PNG dimensions')
