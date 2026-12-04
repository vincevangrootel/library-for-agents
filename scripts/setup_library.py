#!/usr/bin/env python3
"""Create a new library folder from the template.

  setup_library.py DEST [--books DIR] [--no-git]

DEST must not exist or be empty. --books copies every .epub found in DIR into DEST/inbox/.
By default runs `git init` in DEST (the library is meant to be a private Git repo); --no-git skips it. Writes DEST/.library.env with the paths the tools use.
"""

import argparse
import glob
import os
import shutil
import subprocess
import sys

ap = argparse.ArgumentParser()
ap.add_argument("dest")
ap.add_argument("--books")
ap.add_argument("--no-git", action="store_true")
a = ap.parse_args()
repo = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
dest = os.path.abspath(os.path.expanduser(a.dest))
if os.path.exists(dest) and os.listdir(dest):
    sys.exit(f"{dest} is not empty; choose a new or empty folder")
shutil.copytree(os.path.join(repo, "template"), dest, dirs_exist_ok=True)
os.makedirs(os.path.join(dest, "inbox"), exist_ok=True)
os.makedirs(os.path.join(dest, "index"), exist_ok=True)
n = 0
if a.books:
    for f in sorted(glob.glob(os.path.join(os.path.expanduser(a.books), "*.epub"))):
        shutil.copy2(f, os.path.join(dest, "inbox"))
        n += 1
with open(os.path.join(dest, ".library.env"), "w") as f:
    f.write(f'''export LIBRARY_ROOT="{dest}"
export LIBRARY_INDEX="{dest}/index"
export LIBRARY_TOOLS="{repo}"
# Model routes and choices: docs/MODELS.md. Keys go in .env next to this file (gitignored), never in chat or commits.
#
# Atoms + audit (level 3). One of: openrouter (default) | anthropic | openai | claude-code | codex
#   claude-code / codex use your Claude or ChatGPT subscription through their CLI (no token bill, uses plan quota).
export LIBRARY_LLM="openrouter"
# Leave these unset for the route's recommended models, or pin your own:
# export LIBRARY_ATOM_MODEL="deepseek/deepseek-v4.1-flash"
# export LIBRARY_JUDGE_MODEL="anthropic/claude-sonnet-5.5"
#
# Embeddings (levels 2 and 3). Pick before the first book: changing later means re-embedding everything.
#   Subscriptions do not include embeddings, so this always needs an API key.
export LIBRARY_EMBED_PROVIDER="openrouter"          # openrouter | voyage | openai
export LIBRARY_EMBED_MODEL="qwen/qwen3-embedding-8b"
#
# export LIBRARY_PUBLISH_REMOTE=myremote:library   (optional file storage)
''')
with open(os.path.join(dest, ".gitignore"), "w") as f:
    f.write(".library.env\n.env\n.env.*\n*.key\n*.pem\n__pycache__/\n.cache/\ninbox/*.epub\n")
if not a.no_git:
    subprocess.run(["git", "init", "-q", "-b", "main", dest], check=True)
    hook = os.path.join(dest, ".git", "hooks", "pre-push")
    with open(os.path.join(repo, "scripts", "hooks", "pre-push")) as src, open(hook, "w") as f:
        f.write(f"#!{sys.executable}\n" + src.read().split("\n", 1)[1])
    os.chmod(hook, 0o755)
print(
    f"library created at {dest}\n  EPUBs copied to inbox/: {n}\n  git repository: {'no' if a.no_git else 'yes (keep it private)'}\n  next: cd {dest} && python {repo}/library.py estimate"
)
