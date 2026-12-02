# Public and private changesets

The structure and tools are public; the content is not. The history keeps them apart as
two lines, the private one a superset of the public one (the same model as the
synthetic_genealogy project):

```
private   PRIVATE: private/, CLAUDE.local.md
   |
main      public commits: README, CLAUDE.md, docs/, hooks/, tools
```

- **Public** (`main`): generic files only.
- **Private** (`private`): one commit, subject starting `PRIVATE:`, holding `private/` and
  `CLAUDE.local.md`. `.gitignore` lists both, so a public change cannot pick them up by
  accident; in the private commit they are force-tracked.
- Never push `private`. Two guards, set up once per clone:
  - jj: `jj config set --repo git.private-commits 'private:: | description(glob:"PRIVATE:*")'`
  - git: `git config core.hooksPath hooks` (runs `hooks/pre-push`; jj does not run it)

The public remote is `origin`, https://github.com/UncleCJ/angeltech (public line only).
The `private` commit is history, not a backup: it never leaves this computer (backup is
on the roadmap).

## Daily use (jj, colocated)

Work happens on top of `private`, so the private files are on disk:

```bash
jj new private
```

New private files are ignored, so jj skips them until tracked; then fold them in:

```bash
jj file track --include-ignored private/journal/2026/2026-12-02.md
jj squash --into private private/
```

A public change goes below `private` (descendants rebase automatically):

```bash
jj new --no-edit --insert-before private -m "Add a tool"
jj squash --into 'description(exact:"Add a tool")' tools/
jj bookmark set main -r 'private-'
```

Push the public line only: `jj git push -b main` (never `--all`).

## Derived files

`private/health/anamnes.md` is derived from `anamnes.pdf`: `pdftotext`, then section
headings marked (`#` title, `##` sections, `###` the bulleted complaints and episodes) so
it can be read a section at a time. The PDF stays the source.
