# WRAPPED: Your 2026 Wrapped builder (AB Systems, 17 Dec 2026). Source in ../_2026-12-17/pages.py.
# Run: python3 page.py  -> writes index.html next to this file.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
CS = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
sys.path[:0] = [os.path.join(CS, '.claude/skills/content-lead-magnet/kit'), os.path.join(HERE, '..', '_2026-12-17')]
import pages
open(os.path.join(HERE, 'index.html'), 'w').write(pages.build('WRAPPED', os.path.abspath(os.path.join(HERE, '..', '..'))))
