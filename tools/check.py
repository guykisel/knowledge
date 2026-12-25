"""Validate the public Markdown boundary, index and rendered links locally."""
import json
import re
import sys
import tomllib
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit, unquote

BASE = 'https://guykisel.github.io/knowledge/'
REPO = 'https://github.com/guykisel/knowledge'


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def entries(node):
    if isinstance(node, str):
        yield node
    else:
        for child in (node.values() if isinstance(node, dict) else node):
            yield from entries(child)


def sources():
    config = tomllib.loads(Path('zensical.toml').read_text(encoding='utf8'))['project']
    require(config['site_url'] == BASE and config['repo_url'] == REPO, 'Site identity')
    nav = list(entries(config['nav']))
    routes = {}
    for p in Path('docs').rglob('*'):
        require(not p.is_symlink(), 'No linked content')
        if p.is_dir():
            continue
        name = p.relative_to('docs').as_posix()
        require(re.fullmatch(r'[a-z][a-z0-9-]*\.md', name), 'Unexpected file in docs')
        require(nav.count(name) == 1, f'Navigation: {name}')
        raw = p.read_text(encoding='utf8')
        require(not re.search(r'<!--|file:/{2}|[A-Za-z]:[\\/]Users[\\/]|/home/|/Users/|/\.local/|\b127\.0\.0\.1\b', raw, re.I), f'Review content: {name}')
        edit = f'{REPO}/edit/main/docs/{name}'
        notice = ('> <span data-search-exclude>**AI-generated** · Edits welcome. '
                  f'[Edit this page on GitHub]({edit})</span>')
        require(raw.startswith('# ') and raw.splitlines()[2] == notice, f'Disclosure: {name}')
        routes[BASE + ('' if name == 'index.md' else p.stem + '/')] = edit
    require(BASE in routes and len(routes) == len(nav), 'Missing page')
    return routes


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = set()
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        fields = dict(attrs)
        if tag == 'a' and fields.get('href'):
            self.links.add(fields['href'])
        if 'id' in fields:
            self.ids.add(fields['id'])


def rendered(routes):
    site = Path('site')
    index = (site / 'search.json').read_text(encoding='utf8')
    require('Edits welcome.' not in index, 'Notice leaked into search')
    items = json.loads(index)['items']
    require({BASE + i['location'].split('#')[0] for i in items} == routes.keys(), 'Search coverage')
    sitemap = ET.parse(site / 'sitemap.xml')
    require({n.text for n in sitemap.findall('./{*}url/{*}loc')} == routes.keys(), 'Sitemap coverage')
    pages = {}
    for url, edit in routes.items():
        page = (site / url.removeprefix(BASE) / 'index.html').read_text(encoding='utf8')
        parser = Links()
        parser.feed(page)
        require(edit in parser.links and f'rel="canonical" href="{url}"' in page, url)
        require('<strong>AI-generated</strong>' in page, 'Missing notice')
        pages[url] = parser
    for url, page in pages.items():
        for link in page.links:
            dest = urljoin(url, link)
            require(urlsplit(dest).scheme == 'https', f'Unexpected scheme: {url}')
            if dest.startswith(BASE):
                target, _, anchor = dest.partition('#')
                require(target in pages and (not anchor or unquote(anchor) in pages[target].ids), dest)


if __name__ == '__main__':
    if sys.argv[1:] not in (['sources'], ['site']):
        raise SystemExit('Use sources or site')
    routes = sources()
    if sys.argv[1] == 'site':
        rendered(routes)
    print(len(routes), 'pages checked:', sys.argv[1])
