# Changelog

What this workspace gained, newest first, by the day each part came in; later changes are noted
under the part rather than listed again. Public parts only: what changes in `private/` is not
recorded here. The commit log has the detail (`git log -i --grep NAME`); plans are in
[docs/roadmap.md](docs/roadmap.md).

## 2026-12-09

- **Diary context**: a Body source, **`body --day`**, reads Garmin's account export zip
  straight: the night that ended that morning (span, deep, REM, awake, sleep score), Body
  Battery (on waking, high, low, day's end, charged and drained), awake and asleep stress,
  steps, intensity minutes and resting heart rate, and the recorded activities.

## 2026-12-07

- **Diary context** (prototype): `bin/day-context DATE` gathers a day's generated context lines
  into the journal's day file, under `## Context (generated)`, kept apart from the diary's own
  words and replaced in place with `--write`. Its first sources: `skips --day` (listening
  sessions) and **`focus --day`**, stretches of focused work from shell commands and Claude
  prompts.
- **blogger-archive**: a Blogger export as one Markdown file per post, for the essays an old
  blog holds.
- **timefeed** with each prompt (the tool lives in the dotfiles), beside the music feed.

## 2026-12-05

- **Familiar idioms** made public in `docs/familiar-idioms.md`, written by the owner; the
  working list stays private.
- **Quotes** made public in `docs/quotes.md`, with `docs/wallpapers.csv`, the index of the
  desktop wallpapers made from them.

## 2026-12-03

- **Environment as support** (`docs/environment.md`) and a public **music profile**
  (`docs/music.md`, `docs/music.json`): aggregate taste only, no listening history. 12-03:
  stable playlist IDs and listening modes. 12-04: `music.json` as JSON-LD, with identities for
  playlists and artists. 12-05: each built playlist gets a private card. 12-07: a shared-room
  mode.
- **Spotify listening with each prompt** (`musicfeed`, from the dotfiles).
- **music-bake**: review picks from the listening history and emit Shortcut packs for the phone.

## 2026-12-02

- **The workspace**: `CLAUDE.md` (what the repository is for and how to work in it), README,
  and a private line kept apart from the public one (`docs/privacy-workflow.md`, a pre-push
  guard, a jj setting). 12-07: general context rules point to the user-level ground rules.
- **dotfiles-news**: the dotfiles commits since the last session, printed at session start.
- **backup-private**: the private line as an encrypted bundle (`git bundle` + `gpg`), pushed as
  the single commit of a private backup repository.
- **Music tools**: `lastfm-export` (scrobbles to TSV, resumably; 12-03: loved tracks as a
  sidecar), `spotify` (login, export, resolve, fill a playlist; 12-03: playback scopes and a
  token-file override; 12-07: the album of every play, fetched every two hours by a launchd
  agent in the dotfiles), `forgotten-favourites` (tracks once played often and not for years)
  and `playlist-fit` (random tracks that fit a length, one per artist). 12-04: a play log and
  `skips`, which marks likely skips and gives per-artist and per-track votes; playlists of four
  hours. 12-07: cut-short plays, unlogged gaps and a comment sheet; `--day` for diary context.
- **Prescription refills**, described in the roadmap and built the same day as `refill` in the
  dotfiles (reminders through Apple Reminders, from a plain-text log of fills).
