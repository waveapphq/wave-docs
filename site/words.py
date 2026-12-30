#!/usr/bin/env python3
"""Looks at the words of Basics and Details: long sentences, and words that these levels do not use.

  python3 site/words.py                       every page
  python3 site/words.py docs/guide/a.md ...   only these pages

The rules are in the README, section "Change the docs". The text that only Design shows, code, tables of numbers and labels
in quotes are left out. It can be wrong about a word, so the build does not run it: read each line that it prints.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check  # noqa: E402
import ids  # noqa: E402

LONGEST = 27
FILLER = r'simply|just|easily|note that|powerful|seamless(?:ly)?|robust|leverag\w+|util[i]z\w+|in order to|effortless(?:ly)?|' \
         r'comprehensive|various|e\.g\.|i\.e\.|please|of course|basically|actually'
WORDS = [(re.compile(rf"(?<![\w'-])(?:{pattern})(?![\w'-])", re.I), better) for pattern, better in (
    (r"we|our|ours|us|let's", "call the reader 'you'"),
    (FILLER, 'say it without this word'),
    (r'modals?|dialogs?|popovers?', "write 'window'"),
    (r'toasts?', "write 'notice'"),
    (r'sub-?flows?', "write 'the Blocks of the branch'"),
    (r'egress', "write 'lane'"),
    (r'persists?|persisted', "write 'keeps' or 'saves'"),
    (r'invok\w+|instantiat\w+', "write 'runs' or 'makes'"))]
SMALL_BLOCK = re.compile(r"(?<![\w'-])blocks?(?![\w'-])")
# The readers of these folders build WAVE, and the terms of the trade are fine there.
TRADE = ('architecture/', 'ui-design/')


def plain(line):
    """The words that a reader reads, with no code, no labels in quotes, no links and no marks."""
    line = re.sub(r'`[^`]*`', 'code', re.sub(r'!\[[^\]]*\]\([^)]*\)|<[^>]+>', ' ', line))
    line = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', line)
    return re.sub(r'[*_]{1,3}', '', re.sub(r"(?<![\w'])'[^']+'(?!\w)", 'label', line))


def look(path, text):
    found, level = [], None
    for number, line, in_code in ids.text_lines(text):
        fence = None if in_code else check.FENCE.match(line)
        if fence:
            level = fence.group(1).split() or None
        if in_code or fence or line.startswith('#') or 'design' in (level or []):
            continue
        words = plain(line)
        where = f'docs/{path}:{number}'
        if not line.lstrip().startswith('|'):
            for sentence in re.split(r'(?<=[.!?:])\s+', words):
                count = len(sentence.split())
                if count > LONGEST:
                    found.append(f'{where}: a sentence of {count} words: {sentence.strip()[:32]}...')
        for pattern, better in WORDS if not path.startswith(TRADE) else WORDS[:2]:
            for match in dict.fromkeys(pattern.findall(words)):
                found.append(f"{where}: '{match}': {better}")
        if not path.startswith(TRADE):
            for match in dict.fromkeys(SMALL_BLOCK.findall(words)):
                found.append(f"{where}: '{match}': write '{match.capitalize()}'")
    return found


def main(args):
    paths = [os.path.relpath(os.path.abspath(a), check.DOCS).replace(os.sep, '/') for a in args] or ids.pages(check.DOCS)
    found = [line for path in paths for line in look(path, ids.read(os.path.join(check.DOCS, path)))]
    print(*found, f'Lines to read again: {len(found)}', sep='\n')
    return 1 if found else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
