#!/usr/bin/env python3
"""course-sync planner. Decides what is new on Avenue and where each file goes.

State lives in projects/fall-2026/_avenue-meta/sync-state.json:
  {"topics": {"<topicId>": {"mod": "...", "onenote": "done|skip", "notebooklm": "done|skip"}}}

Commands
  plan            read _avenue-meta/toc-latest.json (posted by the Avenue tab), print what is
                  new/changed and the OneNote pages + NotebookLM uploads to make (JSON).
  mark <id...>    mark topic ids as done for both targets (after the uploads worked).
  init            seed state from toc-latest.json, marking everything as already synced.
"""
import json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'projects', 'fall-2026'))
META = os.path.join(ROOT, '_avenue-meta')
STATE = os.path.join(META, 'sync-state.json')
TOC = os.path.join(META, 'toc-latest.json')

# Course folder -> OneNote section name (None = skip OneNote) and NotebookLM notebook URL.
COURSES = {
    '4SL4-ml':            {'onenote': 'MACHINE LEARNING 4SL4', 'nlm': 'https://notebook.google.com/notebook/354633eb-90e5-4876-8b8e-3ed6c85f4ccc'},
    '4TL4-dsp':           {'onenote': 'DSP - 4TL4',            'nlm': 'https://notebook.google.com/notebook/bf844934-3ec1-4066-87de-90e4523af589'},
    '4SS3-smart-systems': {'onenote': 'Smart Systems - 4SS3',  'nlm': 'https://notebook.google.com/notebook/49f7b953-f91b-47ec-aa5c-d7390021f631'},
    '4OI6A-design':       {'onenote': 'CAPSTONE',              'nlm': 'https://notebook.google.com/notebook/07910ae6-6ad7-44e7-8700-17d30a718211'},
    '4A03-ethics':        {'onenote': None,                    'nlm': 'https://notebook.google.com/notebook/a06b8f88-1c6f-4fa2-83d1-bf4ae095c8aa'},
}

# Files never worth a page or a source. Paths are "<module path>/<filename>".
SKIP_ALWAYS = [r'\.(zip|ipynb|mlx|m|py)$', r'Projects? 20\d\d', r'Student List', r'Matrix Cookbook',
               r'Final Report Template', r'Library Session']
SKIP_ONENOTE = [r'Resources/', r'\.pptx$', r'Demo-Schedule-L0[13456]']   # textbook chapters, slide decks, other lab sections
SKIP_NLM = [r'Resources/', r'Demo-Schedule']
ONENOTE_OK = r'\.(pdf|docx)$'
NLM_OK = r'\.(pdf|docx|pptx|md|txt)$'
# A pptx that also exists as a PDF is a duplicate.
SOLUTION = re.compile(r'[ _-]*(sol(ution)?s?|answer)( - copy)?$', re.I)


def load(p, default):
    return json.load(open(p)) if os.path.exists(p) else default


def rel(t):
    return f"{t['folder']}/materials/{t['path'].replace(' / ', '/')}/{t['fn']}"


def hit(patterns, s):
    return any(re.search(p, s, re.I) for p in patterns)


def base_key(fn):
    stem = os.path.splitext(fn)[0]
    stem = re.sub(r'^solutions?[ _-]+', '', stem, flags=re.I)
    return SOLUTION.sub('', stem).lower()


def plan():
    toc = [t for t in load(TOC, []) if t.get('type') == 'File']
    state = load(STATE, {'topics': {}})['topics']
    pdf_stems = {os.path.splitext(t['fn'])[0].lower() for t in toc if t['fn'].lower().endswith('.pdf')}
    new = []
    for t in toc:
        s = state.get(str(t['id']))
        if s and s.get('mod') == t.get('mod'):
            continue
        t['rel'] = rel(t)
        t['status'] = 'changed' if s else 'new'
        new.append(t)

    onenote, nlm = {}, {}
    for t in new:
        c = COURSES.get(t['folder'], {})
        key = f"{t['path']}/{t['fn']}"
        if hit(SKIP_ALWAYS, key):
            continue
        dup_pptx = t['fn'].lower().endswith('.pptx') and os.path.splitext(t['fn'])[0].lower() in pdf_stems
        if c.get('onenote') and re.search(ONENOTE_OK, t['fn'], re.I) and not hit(SKIP_ONENOTE, key):
            onenote.setdefault(c['onenote'], {}).setdefault(base_key(t['fn']), []).append(t['rel'])
        if c.get('nlm') and re.search(NLM_OK, t['fn'], re.I) and not hit(SKIP_NLM, key) and not dup_pptx:
            nlm.setdefault(c['nlm'], []).append(t['rel'])

    # One page per base name; question file first, solution after it.
    pages = []
    for section, groups in onenote.items():
        for k, files in groups.items():
            files.sort(key=lambda f: bool(SOLUTION.search(os.path.splitext(os.path.basename(f))[0])
                                          or os.path.basename(f).lower().startswith('solution')))
            title = os.path.splitext(os.path.basename(files[0]))[0]
            if len(files) > 1:
                title += ' (Q + Sol)'
            pages.append({'section': section, 'title': title, 'files': [os.path.join(ROOT, f) for f in files]})

    out = {
        'new_or_changed': [{'id': t['id'], 'file': t['rel'], 'status': t['status']} for t in new],
        'onenote_pages': pages,
        'notebooklm_uploads': {u: [os.path.join(ROOT, f) for f in fs] for u, fs in nlm.items()},
    }
    print(json.dumps(out, indent=1))


def mark(ids, all_=False):
    toc = {str(t['id']): t for t in load(TOC, [])}
    st = load(STATE, {'topics': {}})
    for i in (toc if all_ else ids):
        t = toc.get(str(i))
        if not t:
            continue
        st['topics'][str(i)] = {'mod': t.get('mod'), 'file': rel(t), 'onenote': 'done', 'notebooklm': 'done'}
    json.dump(st, open(STATE, 'w'), indent=1)
    print(f"state: {len(st['topics'])} topics tracked")


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'plan'
    if cmd == 'plan':
        plan()
    elif cmd == 'mark':
        mark(sys.argv[2:])
    elif cmd == 'init':
        mark([], all_=True)
    else:
        print(__doc__)
