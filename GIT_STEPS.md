# GIT_STEPS.md — UCS 745 Cloud and DevOps, Question 1

Every command run for this assignment, in order, with its real output.

Project: `word-counter-cli` — a small Python CLI word counter.
Branches used: `main`, `feature-emoji-ui`, `feature-table-ui`.
Repository: https://github.com/armaangarg3103/word-counter-cli

---

## Stage 0 — Environment check

```
$ git --version
git version 2.45.2.windows.1

$ python --version
Python 3.10.0
```

The program was run once before any commit, to be sure it worked:

```
$ python word_counter.py sample.txt 5
File: sample.txt
Lines: 4
Words: 45
Characters: 252

Top words (in the order they first appeared):
  git - 3
  is - 2
  a - 6
  distributed - 1
  version - 1
```

---

## Stage 1 — git init and the first commit on main

```
$ git init -b main
Initialized empty Git repository in C:/Users/kriti/Desktop/armaan_devops/.git/

$ git add README.md word_counter.py sample.txt

$ git status
On branch main

No commits yet

Changes to be committed:
  (use "git rm --cached <file>..." to unstage)
        new file:   README.md
        new file:   sample.txt
        new file:   word_counter.py
```

Identity set for this repository so the commit carries the right author:

```
$ git config user.name "Armaan Garg"
$ git config user.email "https://github.com/armaangarg3103"
```

First commit:

```
$ git commit -m "Initial commit: word counter CLI with README"
[main (root-commit) 56fee4e] Initial commit: word counter CLI with README
 3 files changed, 137 insertions(+)
 create mode 100644 README.md
 create mode 100644 sample.txt
 create mode 100644 word_counter.py
```

---

## Stage 1b — Fixing the commit author

The email above was a profile URL, not an email address, so GitHub would not
link the commit to the account. Checked with:

```
$ git log -1 --format='%an <%ae>'
Armaan Garg <https://github.com/armaangarg3103>
```

Nothing had been pushed yet, so the single root commit could safely be
amended. The email was replaced with the GitHub no-reply address and the
commit was re-authored:

```
$ git config user.email "215492518+armaangarg3103@users.noreply.github.com"
$ git config user.email
215492518+armaangarg3103@users.noreply.github.com

$ git commit --amend --reset-author --no-edit
[main 0f49003] Initial commit: word counter CLI with README
 3 files changed, 137 insertions(+)
 create mode 100644 README.md
 create mode 100644 sample.txt
 create mode 100644 word_counter.py

$ git log -1 --format='%an <%ae>'
Armaan Garg <215492518+armaangarg3103@users.noreply.github.com>
```

`--reset-author` replaces the author with the new email; `--no-edit` keeps
the message. The commit hash changed from `56fee4e` to `0f49003`.

---

## Stage 2 — Create the public GitHub repo and push main

An old `origin` remote still pointed at a repository that had been deleted, so
it was removed first:

```
$ git remote remove origin
$ git remote -v
$ gh repo view armaangarg3103/word-counter-cli
GraphQL: Could not resolve to a Repository with the name 'armaangarg3103/word-counter-cli'. (repository)
```

A new public repository was created with the GitHub CLI and added as `origin`,
then `main` was pushed and set to track `origin/main`:

```
$ gh repo create word-counter-cli --public --source=. --remote=origin --description "A small Python CLI word counter (UCS 745 Git lab)"
https://github.com/armaangarg3103/word-counter-cli

$ git remote -v
origin	https://github.com/armaangarg3103/word-counter-cli.git (fetch)
origin	https://github.com/armaangarg3103/word-counter-cli.git (push)

$ git push -u origin main
branch 'main' set up to track 'origin/main'.
To https://github.com/armaangarg3103/word-counter-cli.git
 * [new branch]      main -> main
```

---

## Stage 3 — Branch `feature-emoji-ui`: sort top words by frequency

Created from `main`. The README title and the body of `report_top_words` were
changed so the report sorts by count, highest first:

```
$ git checkout -b feature-emoji-ui
Switched to a new branch 'feature-emoji-ui'

$ git diff
diff --git a/README.md b/README.md
index 90234e1..35551e4 100644
--- a/README.md
+++ b/README.md
@@ -1,4 +1,4 @@
-# word-counter-cli
+# Word Counter CLI - frequency report
 
 A small Python command line tool that reads a text file and reports how many
 lines, words and characters it contains, plus a short "top words" list.
diff --git a/word_counter.py b/word_counter.py
index 4210e3d..1cf277e 100644
--- a/word_counter.py
+++ b/word_counter.py
@@ -52,11 +52,11 @@ def basic_stats(text):
 # entries, cuts that list down to n items, and returns a header line
 # followed by one formatted line per word.
 def report_top_words(counts, n=5):
-    header = "Top words (in the order they first appeared):"
-    ordered = list(counts.items())
+    header = "Top words by frequency (most used first):"
+    ordered = sorted(counts.items(), key=lambda item: -item[1])
     lines = [header]
     for word, freq in ordered[:n]:
-        lines.append("  {} - {}".format(word, freq))
+        lines.append("  {} - used {} time(s)".format(word, freq))
     return lines

$ python word_counter.py sample.txt 5
File: sample.txt
Lines: 4
Words: 45
Characters: 252

Top words by frequency (most used first):
  a - used 6 time(s)
  branch - used 4 time(s)
  git - used 3 time(s)
  the - used 3 time(s)
  is - used 2 time(s)

$ git add word_counter.py README.md
$ git commit -m "Sort top words by frequency, most used first"
[feature-emoji-ui 1bd2706] Sort top words by frequency, most used first
 2 files changed, 4 insertions(+), 4 deletions(-)

$ git push -u origin feature-emoji-ui
remote: 
remote: Create a pull request for 'feature-emoji-ui' on GitHub by visiting:
remote:      https://github.com/armaangarg3103/word-counter-cli/pull/new/feature-emoji-ui
remote: 
branch 'feature-emoji-ui' set up to track 'origin/feature-emoji-ui'.
To https://github.com/armaangarg3103/word-counter-cli.git
 * [new branch]      feature-emoji-ui -> feature-emoji-ui
```

---

## Stage 4 — Branch `feature-table-ui`: sort top words by length

Created from `main` again (not from `feature-emoji-ui`), so both branches start
from the same commit `0f49003`. The **same lines** were changed in a different
way: sort by word length, longest first.

```
$ git checkout main
Your branch is up to date with 'origin/main'.
Switched to branch 'main'

$ git checkout -b feature-table-ui
Switched to a new branch 'feature-table-ui'

$ git diff
diff --git a/README.md b/README.md
index 90234e1..5addd84 100644
--- a/README.md
+++ b/README.md
@@ -1,4 +1,4 @@
-# word-counter-cli
+# Word Counter CLI - longest-word report
 
 A small Python command line tool that reads a text file and reports how many
 lines, words and characters it contains, plus a short "top words" list.
diff --git a/word_counter.py b/word_counter.py
index 4210e3d..e5cac6c 100644
--- a/word_counter.py
+++ b/word_counter.py
@@ -52,11 +52,11 @@ def basic_stats(text):
 # entries, cuts that list down to n items, and returns a header line
 # followed by one formatted line per word.
 def report_top_words(counts, n=5):
-    header = "Top words (in the order they first appeared):"
-    ordered = list(counts.items())
+    header = "Top words by length (longest first):"
+    ordered = sorted(counts.items(), key=lambda item: -len(item[0]))
     lines = [header]
     for word, freq in ordered[:n]:
-        lines.append("  {} - {}".format(word, freq))
+        lines.append("  {} ({} letters) - {}".format(word, len(word), freq))
     return lines

$ python word_counter.py sample.txt 5
File: sample.txt
Lines: 4
Words: 45
Characters: 252

Top words by length (longest first):
  distributed (11 letters) - 1
  lightweight (11 letters) - 1
  branches (8 letters) - 1
  conflict (8 letters) - 1
  version (7 letters) - 1

$ git add word_counter.py README.md
$ git commit -m "Sort top words by length, longest first"
[feature-table-ui c41e431] Sort top words by length, longest first
 2 files changed, 4 insertions(+), 4 deletions(-)

$ git push -u origin feature-table-ui
remote: 
remote: Create a pull request for 'feature-table-ui' on GitHub by visiting:
remote:      https://github.com/armaangarg3103/word-counter-cli/pull/new/feature-table-ui
remote: 
branch 'feature-table-ui' set up to track 'origin/feature-table-ui'.
To https://github.com/armaangarg3103/word-counter-cli.git
 * [new branch]      feature-table-ui -> feature-table-ui
```

---

## Stage 5 — Merge `feature-emoji-ui` into `main` (fast-forward)

`main` had not moved since `feature-emoji-ui` branched off, so Git simply moved
the `main` pointer forward. No merge commit was needed:

```
$ git checkout main
Your branch is up to date with 'origin/main'.
Switched to branch 'main'

$ git merge feature-emoji-ui
Updating 0f49003..1bd2706
Fast-forward
 README.md       | 2 +-
 word_counter.py | 6 +++---
 2 files changed, 4 insertions(+), 4 deletions(-)

$ git push
To https://github.com/armaangarg3103/word-counter-cli.git
   0f49003..1bd2706  main -> main
```

---

## Stage 6 — Merge `feature-table-ui` into `main`: the conflict

```
$ git merge feature-table-ui
Auto-merging README.md
CONFLICT (content): Merge conflict in README.md
Auto-merging word_counter.py
CONFLICT (content): Merge conflict in word_counter.py
Automatic merge failed; fix conflicts and then commit the result.
```

> **Screenshot 1:** merge conflict output (terminal prompt shows `main|MERGING`).

---

## Stage 7 — Inspecting the conflict with `git status` and `git diff`

```
$ git status
On branch main
Your branch is up to date with 'origin/main'.

You have unmerged paths.
  (fix conflicts and run "git commit")
  (use "git merge --abort" to abort the merge)

Unmerged paths:
  (use "git add <file>..." to mark resolution)
	both modified:   README.md
	both modified:   word_counter.py

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	GIT_STEPS.md

no changes added to commit (use "git add" and/or "git commit -a")

$ git diff
diff --cc README.md
index 35551e4,5addd84..0000000
--- a/README.md
+++ b/README.md
@@@ -1,4 -1,4 +1,8 @@@
++<<<<<<< HEAD
 +# Word Counter CLI - frequency report
++=======
+ # Word Counter CLI - longest-word report
++>>>>>>> feature-table-ui
  
  A small Python command line tool that reads a text file and reports how many
  lines, words and characters it contains, plus a short "top words" list.
diff --cc word_counter.py
index 1cf277e,e5cac6c..0000000
--- a/word_counter.py
+++ b/word_counter.py
@@@ -52,11 -52,11 +52,19 @@@ def basic_stats(text)
  # entries, cuts that list down to n items, and returns a header line
  # followed by one formatted line per word.
  def report_top_words(counts, n=5):
++<<<<<<< HEAD
 +    header = "Top words by frequency (most used first):"
 +    ordered = sorted(counts.items(), key=lambda item: -item[1])
 +    lines = [header]
 +    for word, freq in ordered[:n]:
 +        lines.append("  {} - used {} time(s)".format(word, freq))
++=======
+     header = "Top words by length (longest first):"
+     ordered = sorted(counts.items(), key=lambda item: -len(item[0]))
+     lines = [header]
+     for word, freq in ordered[:n]:
+         lines.append("  {} ({} letters) - {}".format(word, len(word), freq))
++>>>>>>> feature-table-ui
      return lines
```

**Reading the markers**

- `<<<<<<< HEAD` to `=======`: the version already on `main` (the frequency
  sort, which came in with `feature-emoji-ui`).
- `=======` to `>>>>>>> feature-table-ui`: the incoming version from the branch
  being merged (the length sort).
- `lines = [header]` and the `for` line are identical on both sides, but they
  sit between changed lines, so Git includes them in the same conflict block.

**Why Git could not merge automatically:** Git compares each branch with their
common ancestor (`0f49003`). If only one side changes a line, Git takes that
change. Here both branches changed the *same lines* of the *same original* to
two different results. Git compares text only and cannot decide which result,
or which mix of the two, is correct, so it stops and asks for a manual decision.

> **Screenshot 2:** `git status` and `git diff` showing the conflict markers.

---

## Stage 8 — Resolving the conflict by hand

Both files were edited by hand in the editor. Every marker was deleted and the
two versions were rewritten into one that keeps both ideas: the report sorts by
frequency (from `feature-emoji-ui`), breaks ties by word length (from
`feature-table-ui`), and shows each word's length as well as its count. The
README title now covers both reports. No `-X ours/theirs`, no
`checkout --ours/--theirs` and no editor "Accept" buttons were used.

Check that no conflict markers remain, then the resolved content:

```
$ grep -nE "^(<<<<<<<|=======|>>>>>>>)" README.md word_counter.py
(no markers left)

$ sed -n 1p README.md
# Word Counter CLI - frequency and word-length report

$ sed -n 50,61p word_counter.py
# Builds the "top words" report as a list of printable lines.
# How it works: takes the word-count dictionary, decides an order for the
# entries, cuts that list down to n items, and returns a header line
# followed by one formatted line per word.
def report_top_words(counts, n=5):
    header = "Top words by frequency (most used first, longer words first on a tie):"
    ordered = sorted(counts.items(), key=lambda item: (-item[1], -len(item[0])))
    lines = [header]
    for word, freq in ordered[:n]:
        lines.append("  {} ({} letters) - used {} time(s)".format(word, len(word), freq))
    return lines
```

> **Screenshot 3:** resolved `word_counter.py` and `README.md` in the editor, with no markers.

---

## Stage 9 — Commit the resolution and push

```
$ git add README.md word_counter.py

$ git status
On branch main
Your branch is up to date with 'origin/main'.

All conflicts fixed but you are still merging.
  (use "git commit" to conclude merge)

Changes to be committed:
	modified:   README.md
	modified:   word_counter.py

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	GIT_STEPS.md

$ git commit -m "Resolve merge conflict between feature-emoji-ui and feature-table-ui"
[main 90d8ffe] Resolve merge conflict between feature-emoji-ui and feature-table-ui

$ git push
To https://github.com/armaangarg3103/word-counter-cli.git
   1bd2706..90d8ffe  main -> main
```

---

## Stage 10 — Pull and the final history graph

```
$ git pull
Already up to date.

$ git log --oneline --graph --all
*   90d8ffe Resolve merge conflict between feature-emoji-ui and feature-table-ui
|\  
| * c41e431 Sort top words by length, longest first
* | 1bd2706 Sort top words by frequency, most used first
|/  
* 0f49003 Initial commit: word counter CLI with README
```

The graph shows both branches starting at `0f49003`, `main` fast-forwarding to
`1bd2706`, and the merge commit `90d8ffe`, which has two parents, joining them.

> **Screenshot 4:** `git pull` and `git log --oneline --graph --all`.

---

## Stage 11 — The program still runs after the merge

```
$ python word_counter.py sample.txt 5
File: sample.txt
Lines: 4
Words: 45
Characters: 252

Top words by frequency (most used first, longer words first on a tie):
  a (1 letters) - used 6 time(s)
  branch (6 letters) - used 4 time(s)
  git (3 letters) - used 3 time(s)
  the (3 letters) - used 3 time(s)
  is (2 letters) - used 2 time(s)
```

---

## Final merged code — `report_top_words` in `word_counter.py`

```python
# Builds the "top words" report as a list of printable lines.
# How it works: takes the word-count dictionary, decides an order for the
# entries, cuts that list down to n items, and returns a header line
# followed by one formatted line per word.
def report_top_words(counts, n=5):
    header = "Top words by frequency (most used first, longer words first on a tie):"
    ordered = sorted(counts.items(), key=lambda item: (-item[1], -len(item[0])))
    lines = [header]
    for word, freq in ordered[:n]:
        lines.append("  {} ({} letters) - used {} time(s)".format(word, len(word), freq))
    return lines
```

The full file is in the repository:
https://github.com/armaangarg3103/word-counter-cli/blob/main/word_counter.py

---

## Commands used, mapped to the assignment

| Required operation | Where |
|---|---|
| `git init` | Stage 1 |
| connect to GitHub remote | Stage 2 (`gh repo create … --remote=origin`) |
| `git add` / `git commit` | Stages 1, 3, 4, 9 |
| `git push` | Stages 2, 3, 4, 5, 9 |
| `git pull` | Stage 10 |
| `git merge` (fast-forward + conflicting) | Stages 5, 6 |
| `git status` / `git diff` to inspect the conflict | Stage 7 |
| manual resolution + merge commit | Stages 8, 9 |
