"""Finds the IDs of the docs: where each one is defined, and where each one is named.

A requirement, such as REQ-3.1.3.14, is defined by its line in a list of docs/requirements/. A constraint (CON-), an
assumption (ASM-) and an idea for later (FUT-) are defined the same way. A design decision, such as CANVAS-72, is
defined by the first cell of its row in a table of design decisions.
"""
import os
import re

REQUIREMENT = re.compile(r'^\s*[-*] ((?:REQ|CON|ASM|FUT)-\d+(?:\.\d+)*)(?=:)')
DECISION = re.compile(r'^\|\s*([A-Z][A-Z0-9]*(?:-[A-Z][A-Z0-9]*)*-\d+[a-z]?)\s*\|')
# An ID in a text. The look around it leaves out a part of a longer name, such as REQ-3.2.3.1-9 or UTF-8-BOM.
NAMED = re.compile(r'(?<![\w.#/-])((?:REQ|CON|ASM|FUT)-\d+(?:\.\d+)*|[A-Z][A-Z0-9]*(?:-[A-Z][A-Z0-9]*)*-\d+[a-z]?)(?![\w-]|\.\d)')
# Names of standards and formats that look like an ID.
NO_ID = re.compile(r'^(?:UTF|SHA|AES|ISO|IEEE|RFC|CVE|HTTP|TLS|WS|X|RS|ES|HS|PKCS|CP|WIN|LATIN|EC|ED|RSA|CA|IPV|TCP|UDP)-')
CODE_FENCE = re.compile(r'^\s*(`{3,}|~{3,})')


def read(path):
    with open(path, encoding='utf8') as file:
        return file.read()


def write(path, text):
    with open(path, 'w', encoding='utf8') as file:
        file.write(text)


def pages(root):
    """The path of each Markdown file of the docs, from the docs folder, in order."""
    found = []
    for base, folders, names in os.walk(root):
        folders[:] = sorted(f for f in folders if not f.startswith('.'))
        found += [os.path.relpath(os.path.join(base, n), root).replace(os.sep, '/') for n in sorted(names) if n.endswith('.md')]
    return found


def text_lines(text):
    """Each line with its number, and whether it is part of a code block."""
    mark = None
    for number, line in enumerate(text.split('\n'), 1):
        fence = CODE_FENCE.match(line)
        if mark:
            yield number, line, True
            if fence and fence.group(1).startswith(mark) and line.strip() == fence.group(1):
                mark = None
        elif fence:
            mark = fence.group(1)
            yield number, line, True
        else:
            yield number, line, False


def defined_on(path, line):
    """The ID that a line of a page defines, or None."""
    if path.startswith('requirements/'):
        match = REQUIREMENT.match(line)
        if match:
            return match.group(1)
    match = DECISION.match(line)
    return match.group(1) if match and not NO_ID.match(match.group(1)) else None


def definitions(root):
    """{ID: [(page, line number), ...]} of every ID that the docs define."""
    found = {}
    for path in pages(root):
        for number, line, in_code in text_lines(read(os.path.join(root, path))):
            wanted = None if in_code else defined_on(path, line)
            if wanted:
                found.setdefault(wanted, []).append((path, number))
    return found
