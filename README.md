# angeltech

A personal workspace where Claude Code and I think together: reflection and diary,
philosophy, and small everyday utilities. It is built to be context-efficient: little is
loaded by default, and longer material is read a section at a time when a conversation
needs it.

The structure, conventions and tools are public. Everything personal lives in `private/`
and one private commit that never leaves this computer
([docs/privacy-workflow.md](docs/privacy-workflow.md)).

Mobile capture and general shell helpers live in the dotfiles repository next to this one;
this repository holds what is specific to the work here.

## Layout

| Path | What |
| --- | --- |
| `CLAUDE.md` | How Claude works here (always loaded, kept short) |
| `CHANGELOG.md` | What the workspace gained and when (public parts; plans in `docs/roadmap.md`) |
| `CLAUDE.local.md` | Private: a short working profile (always loaded) |
| `private/health/` | Private: background documents, e.g. a care anamnesis (PDF + sectioned Markdown) |
| `private/journal/YYYY/YYYY-MM-DD.md` | Private: diary, one file per day |
| `private/people.md` | Private: who is who, one line each |
| `private/reading.md` | Private: what CJ reads and quotes, by author and work |
| `private/quotes.md` | Private: reinforcing quotes (source for the desktop wallpapers) |
| `private/idioms.md` | Private: familiar idioms, shared shorthand with agreed meanings (always loaded) |
| `private/notes/` | Private: philosophy and other running notes, one topic per file |
| `docs/` | Public: privacy workflow, roadmap, environment as support, quotes (`quotes.md`, wallpaper index `wallpapers.csv`), music profile (`music.md`, `music.json`) |
| `bin/dotfiles-news` | Prints dotfiles commits since the last session (run at session start) |
| `bin/backup-private` | Backs up the private line as an encrypted bundle (see docs/privacy-workflow.md) |
| `bin/lastfm-export` | Exports a last.fm user's scrobbles to TSV, resumably |
| `bin/spotify` | Spotify Web API helper: login, export, remove, resolve, fill a playlist |
| `bin/forgotten-favourites` | Lists tracks once played often and not for years, from the scrobbles |
| `bin/playlist-fit` | Picks random tracks that fit a length, one per artist |
| `bin/skips` | Marks likely skips in a play log (`spotify recent`); per-artist and per-track votes; a sheet to comment on |
| `bin/focus` | Stretches of focused work in a day, from shell history and Claude prompts, for the journal |
| `bin/day-context` | Gathers a day's context lines (music, focus) into the journal's generated section |
| `bin/blogger-archive` | Turns a Blogger export (Takeout `feed.atom`) into one Markdown file per post, with an index |
| `bin/music-bake.py` | Reviews listening-history picks and emits Shortcut packs for the phone |
| `bin/focus` | Stretches of focused work (shell commands, Claude prompts) for a day |
| `bin/day-context` | Gathers a day's generated context lines into the journal day file |
| `bin/blogger-archive` | A Blogger export as one Markdown file per post |
| `hooks/pre-push` | Guard against pushing private commits with git |
