#!/usr/bin/env python3
"""Builds the docs as the files that https://waveapp.dev/docs/ serves. Run it from the top of the repo:

  python3 site/build.py [--out <folder>]

It stops on the first check that fails, so a broken link never goes online. The steps:

  1. Runs site/check.py and `nerddocs check`.
  2. Copies docs/ to a work folder. There it leaves out what only the repo shows, and turns each ID that a page names,
     such as REQ-3.1.3.14 or CANVAS-72, into a link to the place that defines it.
  3. Runs `nerddocs export` on the copy.
  4. Gives each page what a public page needs in its head: a description, its own address, an icon, a card for links in
     chats, and a content policy with the hash of each of its scripts. It also puts the header of waveapp.dev on top,
     from site/header.html.
  5. Adds .htaccess, sitemap.xml, llms.txt and files.json, the list of all files with their hashes.

Only the repo shows a line that holds the mark <!-- repo-only -->. The mark in a heading leaves out its whole section.

NERDDOCS names another command than `npx nerddocs@1`, such as a local copy.
"""
import argparse
import base64
import hashlib
import html
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check  # noqa: E402
import ids  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, 'docs')
ADDRESS = 'https://waveapp.dev/docs/'
SITE = 'WAVE docs'
SOURCE = 'https://raw.githubusercontent.com/waveapphq/wave-docs/master/docs/'
ABOUT = 'How WAVE works, from the basics to its full design: tests, Blocks, variables, runs, reports and AI assistants.'
MARK = '<!-- repo-only -->'
# Words that no page of waveapp.dev shows, each with the phrases that may hold it.
HIDDEN_WORDS = {'LDAP': ['directory (LDAP) address', 'directory address (LDAP)']}
NERDDOCS = shlex.split(os.environ.get('NERDDOCS', 'npx --yes nerddocs@1'))


class BuildError(Exception):
    pass


def run(*args):
    done = subprocess.run([*NERDDOCS, *args], capture_output=True, text=True)
    return done.returncode, (done.stdout + done.stderr).strip()


# ---- the copy of the docs

def without_repo_only(text):
    out, skip = [], None
    for _, line, in_code in ids.text_lines(text):
        heading = None if in_code else re.match(r'^(#{1,6})\s', line)
        if skip and heading and len(heading.group(1)) <= skip:
            skip = None
        if skip and re.match(r'^ {0,3}:::', line):
            out.append(line)
            continue
        if skip:
            continue
        if MARK in line and not in_code:
            if heading:
                skip = len(heading.group(1))
            continue
        out.append(line)
    return '\n'.join(out)


def link_ids(path, text, defined):
    """The text with an anchor at each ID that it defines, and a link at each other ID that the docs define."""
    folder = os.path.dirname(path)

    def link(match):
        name = match.group(1)
        if name not in defined:
            return name
        page = defined[name][0][0]
        target = '' if page == path else os.path.relpath(page, folder or '.').replace(os.sep, '/')
        return f'[{name}]({target}#{name})'

    out = []
    for _, line, in_code in ids.text_lines(text):
        if in_code or re.match(r'^\s*(?:#{1,6}\s|:::)', line):
            out.append(line)
            continue
        own = ids.defined_on(path, line)
        start = ''
        if own:
            at = line.index(own) + len(own)
            start, line = line[:at].replace(own, f'<span id="{own}">{own}</span>'), line[at:]
        # Code, links and HTML stay as they are.
        parts = re.split(r'(`+[^`]*`+|!?\[[^\]]*\]\([^)]*\)|<[^>]+>)', line)
        out.append(start + ''.join(part if i % 2 else ids.NAMED.sub(link, part) for i, part in enumerate(parts)))
    return '\n'.join(out)


def staged(work):
    copy = os.path.join(work, SITE)
    shutil.copytree(DOCS, copy, ignore=shutil.ignore_patterns('.*'))
    for path in ids.pages(copy):
        full = os.path.join(copy, path)
        text = without_repo_only(ids.read(full))
        ids.write(full, text)
    defined = ids.definitions(copy)
    for path in ids.pages(copy):
        full = os.path.join(copy, path)
        text = ids.read(full)
        for word, phrases in HIDDEN_WORDS.items():
            rest = text
            for phrase in phrases:
                rest = rest.replace(phrase, '')
            if re.search(rf'\b{word}\b', rest, re.I):
                raise BuildError(f'docs/{path} shows the word {word}. Mark the line with {MARK}')
        ids.write(full, link_ids(path, text, defined))
    return copy


# ---- the pages of the export

def plain(text):
    """The text of a Markdown paragraph with no marks."""
    text = re.sub(r'!?\[([^\]]*)\]\([^)]*\)', r'\1', text)
    text = re.sub(r'<[^>]+>', '', text)
    return re.sub(r'\s+', ' ', re.sub(r'[*`]', '', text)).strip()


def description(text):
    """The first paragraph that a page shows at its plainest level, cut at a sentence to 200 characters."""
    levels = {}
    for heading, by_level in check.sections(text).items():
        for level, lines in by_level.items():
            levels.setdefault(level, []).extend(line for _, line in lines)
    for level in check.LEVELS:
        for line in levels.get(level, []):
            if re.match(r'^\s*(?:[|>#`]|[-*+] |\d+[.)] |!\[|\*\*(?:REQ)|<|```)', line):
                continue
            words = plain(line)
            if len(words) < 30:
                continue
            short = ''
            for sentence in re.split(r'(?<=[.!?])\s+', words):
                if short and len(short) + len(sentence) > 199:
                    break
                short = f'{short} {sentence}'.strip()
            return short if len(short) <= 200 else short[:197].rsplit(' ', 1)[0] + '...'
    return ABOUT


def script_hashes(page):
    """The hash of each script that the page runs from its own text."""
    found = []
    for attributes, body in re.findall(r'<script([^>]*)>(.*?)</script>', page, re.S):
        if 'src=' in attributes or 'application/json' in attributes:
            continue
        found.append("'sha256-" + base64.b64encode(hashlib.sha256(body.encode()).digest()).decode() + "'")
    return list(dict.fromkeys(found))


def with_head(page, address, title, about):
    policy = ("default-src 'self'; script-src 'self' " + ' '.join(script_hashes(page))
              + "; style-src 'self' 'unsafe-inline'; img-src 'self' data:; font-src 'self'; connect-src 'self'; "
                "frame-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self'")
    quote = lambda text: html.escape(text, quote=True)
    head = [f'<meta http-equiv="Content-Security-Policy" content="{quote(policy)}">',
            f'<meta name="description" content="{quote(about)}">',
            f'<link rel="canonical" href="{quote(address)}">',
            '<link rel="icon" href="/favicon.svg" type="image/svg+xml">',
            '<link rel="icon" href="/favicon.ico" sizes="32x32">',
            '<link rel="apple-touch-icon" href="/apple-touch-icon.png">',
            f'<meta property="og:site_name" content="{SITE}">',
            '<meta property="og:type" content="article">',
            '<meta property="og:locale" content="en_US">',
            f'<meta property="og:title" content="{quote(title)}">',
            f'<meta property="og:description" content="{quote(about)}">',
            f'<meta property="og:url" content="{quote(address)}">',
            '<meta property="og:image" content="https://waveapp.dev/media/social-card.png">',
            '<meta name="twitter:card" content="summary_large_image">']
    page = page.replace('<html lang="en">', '<html lang="en-US">', 1)
    # The policy comes before every script, since it holds only for what follows it.
    return page.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n' + '\n'.join(head), 1)


def with_header(page):
    """The page below the header of waveapp.dev. Its styles go last in the head, so they win over the ones of nerDDocs."""
    styles, header = re.fullmatch(r'(.*</style>\n)(<header .*</header>\n)', ids.read(os.path.join(ROOT, 'site', 'header.html')), re.S).groups()
    if page.count('</head>') != 1 or page.count('<body>') != 1:
        raise BuildError('A page of the export has no single </head> and <body>, so the header has no place')
    return page.replace('</head>', styles + '</head>').replace('<body>', '<body>\n' + header.rstrip('\n'))


def address_of(path):
    """The address of the page of a Markdown file, as nerDDocs gives it: the path with no order prefixes."""
    parts = [re.sub(r'^\d{1,3}[-_. ]+(?=.)', '', part) for part in path[:-len('.md')].split('/')]
    return '/'.join(parts) + '.html'


def title_of(text):
    match = re.search(r'^#\s+(.*?)\s*$', text, re.M)
    return plain(match.group(1)) if match else SITE


def finish(out, copy):
    config = json.loads(ids.read(os.path.join(copy, 'nerddocs.json')))
    names = {d['folder']: d.get('name', d['folder']) for d in config['dimensions']}
    listed = []
    for path in ids.pages(copy):
        source = ids.read(os.path.join(copy, path))
        address, target = address_of(path), os.path.join(out, address_of(path))
        if not os.path.exists(target):
            raise BuildError(f'The export has no page {address} for docs/{path}')
        title, about = title_of(source), description(source)
        page = ids.read(target)
        ids.write(target, with_header(with_head(page, ADDRESS + address, title, about)))
        listed.append((path, address, title, about))
    for extra in ('index.html', '__nerddocs/theme-preview.html'):
        target = os.path.join(out, extra)
        page = ids.read(target)
        if extra == 'index.html':
            page = with_header(page)
        first = ADDRESS + listed[0][1] if extra == 'index.html' else ADDRESS + extra
        ids.write(target, with_head(page, first, SITE, ABOUT))
    folder_pages(out, [address for _, address, _, _ in listed])
    sitemap = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
               *(f'  <url><loc>{html.escape(ADDRESS + address)}</loc></url>' for _, address, _, _ in listed), '</urlset>', '']
    ids.write(os.path.join(out, 'sitemap.xml'), '\n'.join(sitemap))
    guide = [f'# {SITE}', '', f'> {ABOUT}', '',
             'Each page holds its text at three levels. Basics says what a thing is, Details gives each setting and rule, and '
             'Design holds the full design with its requirement and decision IDs. In the Markdown file of a page, a line such '
             'as `::: details design` starts the text of those levels, and `:::` ends it.', '']
    for folder, name in names.items():
        guide += [f'## {name}', '']
        guide += [f'- [{title}]({SOURCE}{path}): {about}' for path, _, title, about in listed if path.startswith(folder + '/')]
        guide.append('')
    ids.write(os.path.join(out, 'llms.txt'), '\n'.join(guide))
    shutil.copyfile(os.path.join(ROOT, 'site', 'htaccess'), os.path.join(out, '.htaccess'))
    return len(listed)


def folder_pages(out, addresses):
    """A page for each folder that has none, which opens the first page in it, for a reader who cuts an address short."""
    first = {}
    for address in addresses:
        folder = os.path.dirname(address)
        while folder:
            first.setdefault(folder, address)
            folder = os.path.dirname(folder)
    for folder, address in first.items():
        target = os.path.join(out, folder, 'index.html')
        if os.path.exists(target):
            continue
        to = html.escape(os.path.relpath(address, folder).replace(os.sep, '/'), quote=True)
        page = ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
                f'<title>{SITE}</title>\n<script>location.replace("{to}" + location.hash)</script>\n'
                f'<noscript><meta http-equiv="refresh" content="0; url={to}"></noscript>\n'
                f'</head>\n<body><a href="{to}">{SITE}</a></body>\n</html>\n')
        ids.write(target, with_head(page, ADDRESS + address, SITE, ABOUT))


def commit():
    run_ = subprocess.run(['git', '-C', ROOT, 'rev-parse', 'HEAD'], capture_output=True, text=True)
    return run_.stdout.strip() if run_.returncode == 0 else ''


def write_list(out):
    files = {}
    for base, _, names in os.walk(out):
        for name in names:
            full = os.path.join(base, name)
            with open(full, 'rb') as file:
                files[os.path.relpath(full, out).replace(os.sep, '/')] = hashlib.sha256(file.read()).hexdigest()
    files.pop('files.json', None)
    listed = {'commit': os.environ.get('DOCS_COMMIT') or commit(), 'files': dict(sorted(files.items()))}
    ids.write(os.path.join(out, 'files.json'), json.dumps(listed, indent=1) + '\n')
    return len(files)


def main():
    parser = argparse.ArgumentParser(description='Builds the docs for waveapp.dev/docs.')
    parser.add_argument('--out', default=os.path.join(ROOT, '.out', 'site'))
    out = os.path.abspath(parser.parse_args().out)
    found = check.problems()
    if found:
        raise BuildError('\n'.join([*found, f'Problems: {len(found)}']))
    code, printed = run('check', DOCS)
    if code:
        raise BuildError(printed)
    with tempfile.TemporaryDirectory() as work:
        copy = staged(work)
        code, printed = run('check', copy)
        if code:
            raise BuildError('The links that the build made are broken:\n' + printed)
        code, printed = run('export', copy, '--out', out)
        if code:
            raise BuildError(printed)
        count = finish(out, copy)
    files = write_list(out)
    print(f'Pages: {count}\nFiles: {files}\nFolder: {out}\nAddress: {ADDRESS}')


if __name__ == '__main__':
    try:
        main()
    except BuildError as error:
        print(error, file=sys.stderr)
        sys.exit(1)
