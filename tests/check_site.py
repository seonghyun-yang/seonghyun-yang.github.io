"""Check generated local links and CV privacy; standard library only."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse, unquote
import sys

root = Path(sys.argv[1] if len(sys.argv) > 1 else '_site')
class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls=[]
    def handle_starttag(self, tag, attrs):
        for k,v in attrs:
            if k in ('href','src') and v:
                self.urls.append(v)
fail=[]
for path in root.rglob('*.html'):
    s=path.read_text(encoding='utf-8')
    for invalid in ('Your Sidebar Name','Red Brick University','none@example.org','Paper Title Number','Your Name / Site Title'):
        if invalid in s: fail.append(f'{path}: sample text {invalid}')
    parser=Links(); parser.feed(s)
    for url in parser.urls:
        u=urlparse(url)
        if u.scheme not in ('','http','https') or (u.netloc and u.netloc not in ('seonghyun-yang.github.io','localhost:4000','127.0.0.1:4000')): continue
        if not u.path: continue
        target=root/unquote(u.path.lstrip('/')) if u.path.startswith('/') else path.parent/unquote(u.path)
        if target.is_dir(): target=target/'index.html'
        if not target.exists(): fail.append(f'{path}: broken {url}')
for f in ['index.html','cv/index.html','files/CV.pdf','assets/css/main.css','assets/js/main.min.js']:
    if not (root/f).is_file(): fail.append(f'missing {f}')
if (root/'files/CV.pdf').exists() and (root/'files/CV.pdf').read_bytes()[:4]!=b'%PDF': fail.append('CV not PDF')
if fail:
    print('\n'.join(fail)); sys.exit(1)
print('PASS: required pages, local links and assets, and CV PDF signature.')
