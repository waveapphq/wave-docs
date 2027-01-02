#!/usr/bin/env python3
"""Checks the docs for what `npx nerddocs check` does not look at. Run it from the top of the repo:

  python3 site/check.py               every page
  python3 site/check.py --changed <commit>   also lists what to read again after a change since the commit: each section
                                      whose text changed at Design alone, and each section that links to a changed one

It prints each problem with its file and line, then the count, and exits with 1 when there is one:

  Defined twice     an ID that two rows or lines define
  Not defined       a requirement or a design decision that a page names and no page defines
  ID above Design   an ID in the text of Basics or Details, outside docs/requirements/
  Level left out    a section with text at Basics and none at Details, or with text at either and none at Design
  Long dash         an em dash or an en dash
  Picture from another site   the site shows only pictures of https://waveapp.dev and of the docs folder
  Picture with no words       a picture with no text for a reader who does not see it
"""
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ids  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, 'docs')
LEVELS = ['basics', 'details', 'design']
FENCE = re.compile(r'^ {0,3}:::[ \t]*(.*?)[ \t]*$')
KNOWN_GAPS = os.path.join(ROOT, 'site', 'known-gaps.txt')
PICTURE = re.compile(r'!\[([^\]]*)\]\(([^)\s]+)[^)]*\)|<img\s([^>]*)>')


def sections(text):
    """The text of each section of a page at each level: {heading: {level: [(line number, line), ...]}}."""
    found, heading, level = {'': {}}, '', LEVELS
    for number, line, in_code in ids.text_lines(text):
        fence = None if in_code else FENCE.match(line)
        if fence:
            level = fence.group(1).split() or LEVELS
            continue
        title = None if in_code else re.match(r'^##\s+(.*?)\s*$', line)
        if title:
            heading = title.group(1)
            found.setdefault(heading, {})
            continue
        if line.strip() and not re.match(r'^#{1,6}\s', line):
            for each in level:
                found[heading].setdefault(each, []).append((number, line))
    return found


def gaps():
    """The IDs that the docs name and that have no definition by decision, one on a line, with the reason after '#'."""
    if not os.path.exists(KNOWN_GAPS):
        return set()
    return {line.split('#')[0].strip() for line in ids.read(KNOWN_GAPS).split('\n') if line.split('#')[0].strip()}


def pictures(line):
    """The words and the address of each picture of a line, in Markdown or in HTML."""
    for match in PICTURE.finditer(re.sub(r'`[^`]*`', '', line)):
        if match.group(3) is None:
            yield match.group(1), match.group(2)
        else:
            has = dict(re.findall(r'([a-z]+)="([^"]*)"', match.group(3)))
            yield has.get('alt', ''), has.get('src', '')


def problems():
    found, defined, known = [], ids.definitions(DOCS), gaps()
    for name, places in defined.items():
        for path, number in places[1:]:
            found.append(f'docs/{path}:{number}: Defined twice: {name}, first in docs/{places[0][0]}:{places[0][1]}')
    prefixes = {re.sub(r'-\d+[a-z]?$', '', name) for name in defined if not name.startswith(('REQ', 'CON', 'ASM', 'FUT'))}
    for path in ids.pages(DOCS):
        text = ids.read(os.path.join(DOCS, path))
        for number, line, in_code in ids.text_lines(text):
            if re.search('[\u2013\u2014]', line):
                found.append(f'docs/{path}:{number}: Long dash')
            if in_code:
                continue
            for words, address in pictures(line):
                if re.match(r'(?:https?:)?//', address) and not address.startswith('https://waveapp.dev/'):
                    found.append(f'docs/{path}:{number}: Picture from another site: {address}')
                if not words.strip():
                    found.append(f'docs/{path}:{number}: Picture with no words: {address}')
            for name in ids.NAMED.findall(re.sub(r'`[^`]*`', '', line)):
                is_requirement = name.startswith(('REQ-', 'CON-', 'ASM-', 'FUT-'))
                if name in defined or name in known or ids.NO_ID.match(name):
                    continue
                if is_requirement or re.sub(r'-\d+[a-z]?$', '', name) in prefixes:
                    found.append(f'docs/{path}:{number}: Not defined: {name}')
        for heading, levels in sections(text).items():
            where = f"docs/{path}: '{heading or 'top of the page'}'"
            if 'basics' in levels and 'details' not in levels:
                found.append(f'{where}: Level left out: Details')
            if ('basics' in levels or 'details' in levels) and 'design' not in levels:
                found.append(f'{where}: Level left out: Design')
            if path.startswith('requirements/'):
                continue
            shown = {number: line for each in ('basics', 'details') for number, line in levels.get(each, [])}
            for number, line in sorted(shown.items()):
                names = [n for n in ids.NAMED.findall(re.sub(r'`[^`]*`', '', line)) if n in defined]
                if names:
                    found.append(f"docs/{path}:{number}: ID above Design: {', '.join(names)}")
    return found


def stale_levels(before, after):
    """Each section whose text at Design changed while Basics and Details stayed the same: [(page, heading), ...]."""
    found = []
    for path, text in after.items():
        if before.get(path) in (None, text):
            continue
        was, now = sections(before[path]), sections(text)
        lines = lambda levels, each: [line for _, line in levels.get(each, [])]
        for heading, levels in now.items():
            if heading in was and 'details' in levels and lines(was[heading], 'design') != lines(levels, 'design') \
                    and all(lines(was[heading], each) == lines(levels, each) for each in ('basics', 'details')):
                found.append((path, heading))
    return found


def changed_sections(before, after):
    """Each section with a change at any level."""
    text = lambda levels: {each: [line for _, line in lines] for each, lines in levels.items()}
    found = set()
    for path, page in after.items():
        if before.get(path) == page:
            continue
        was = {heading: text(levels) for heading, levels in sections(before.get(path) or '').items()}
        found |= {(path, heading) for heading, levels in sections(page).items() if heading and text(levels) != was.get(heading)}
    return found


def anchor(heading):
    """The address of a heading in a link, such as 'stop-the-run' of 'Stop the run'."""
    return re.sub(r'\s+', '-', re.sub(r'[^\w\s-]', '', heading.lower()).strip())


def links_to(pages, targets):
    """Each section, outside the targets themselves, with a link to the heading of one of them."""
    wanted, found = {(path, anchor(heading)) for path, heading in targets}, []
    for path, text in sorted(pages.items()):
        for heading, levels in sections(text).items():
            if (path, heading) in targets:
                continue
            words = '\n'.join(line for lines in levels.values() for _, line in lines)
            for page, place in re.findall(r'\]\(([^)#\s]*)#([^)\s]+)\)', words):
                page = os.path.normpath(os.path.join(os.path.dirname(path), page)).replace(os.sep, '/') if page else path
                if (page, place.split('/')[-1]) in wanted:
                    found.append(f'docs/{path}: {repr(heading) if heading else "the top of the page"}')
                    break
    return found


def since(commit):
    """The pages as they were at the commit, and as they are now."""
    def git(*args):
        done = subprocess.run(['git', '-C', ROOT, *args], capture_output=True, text=True)
        if done.returncode:
            sys.exit(f'--changed needs a git clone and a commit or a branch that it knows: {done.stderr.strip()}')
        return done.stdout
    was = {name[len('docs/'):] for name in git('ls-tree', '-r', '--name-only', commit, '--', 'docs').split('\n') if name.endswith('.md')}
    touched = {name[len('docs/'):] for name in git('diff', '--name-only', '--relative', commit, '--', 'docs').split('\n')}
    after = {path: ids.read(os.path.join(DOCS, path)) for path in ids.pages(DOCS)}
    before = {path: git('show', f'{commit}:./docs/{path}') if path in touched else after.get(path) for path in was}
    return before, after


def main(args):
    if args[:1] == ['--changed'] and len(args) == 2:
        before, after = since(args[1])
        stale = [f"docs/{path}: '{heading or 'top of the page'}'" for path, heading in stale_levels(before, after)]
        linked = links_to(after, changed_sections(before, after))
        print(*stale, f'Sections that changed at Design alone: {len(stale)}', '', sep='\n')
        print(*linked, f'Sections that link to a changed one, and may tell the old fact: {len(linked)}', '', sep='\n')
    found = problems()
    for line in found:
        print(line)
    print(f'Problems: {len(found)}')
    return 1 if found else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
