#!/usr/bin/env python3
"""Install the reel-formats skill into ~/.claude/skills (Claude Code) and remember where this repo lives.

  python3 install.py          # symlink (copy on Windows)
  python3 install.py --copy
"""
import os, shutil, sys

ROOT = os.path.dirname(os.path.realpath(__file__))
DEST = os.path.join(os.path.expanduser('~/.claude/skills'), 'reel-formats')
os.makedirs(os.path.dirname(DEST), exist_ok=True)
if os.path.islink(DEST) or os.path.isfile(DEST):
    os.remove(DEST)
elif os.path.isdir(DEST):
    shutil.rmtree(DEST)
if '--copy' in sys.argv or os.name == 'nt':
    shutil.copytree(os.path.join(ROOT, 'skill'), DEST)
else:
    os.symlink(os.path.join(ROOT, 'skill'), DEST)
open(os.path.expanduser('~/.reel-templates-home'), 'w').write(ROOT)
print(f'Installed reel-formats skill -> {DEST}. Repo: {ROOT}')
if not os.path.exists(os.path.expanduser('~/.video-editing-skills-home')):
    print('Note: also install the skills engine: git clone https://github.com/sangramdeb90-art/video-editing-skills ~/video-editing-skills '
          '&& python3 ~/video-editing-skills/install.py')
