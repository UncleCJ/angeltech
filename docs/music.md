# Music

A public, aggregate picture of my listening: what I return to, the playlists I use and what
for. Derived from about 111,000 last.fm scrobbles (2005–2026) and my Spotify playlists. The
raw history stays private. Machine-readable twin: [music.json](music.json), for phone
Shortcuts and other tools. Background: [environment.md](environment.md).

## What I return to

Top artists by scrobbles, per period:

| Period | Artists |
| --- | --- |
| 2005–06 | Johnny Cash, bob hund, Nine Inch Nails, Rammstein, Pink Floyd, Doris, Svenska Akademien, Nick Cave and the Bad Seeds, Air, R.E.M., Donovan, Doktor Kosmos |
| 2007–14 | Depeche Mode, Kent, Doktor Kosmos, Johnny Cash, bob hund, R.E.M., The Magnetic Fields, Aphex Twin, Snog, The Magic Numbers, Timbuktu, Air |
| 2017–26 | Depeche Mode, Johnny Cash, Doktor Kosmos, Kent, R.E.M., The Magnetic Fields, Timbuktu, Nick Cave & the Bad Seeds, Freddie Wadling, Emil Jensen, Air, Rammstein |

A stable core for almost twenty years (Cash, Depeche Mode, Doktor Kosmos, Kent, R.E.M.,
The Magnetic Fields, Air), and few new names since about 2007: the reason for building
discovery tools at all.

## Strands

Not categories, just threads that run through it:

- **Words that carry:** songwriters and voices (Cash, Cohen, Cave, Wadling), puns and wordplay
  (bob hund, Doktor Kosmos, Babian), audacious humour.
- **Synth and industrial:** Depeche Mode, Snog, Covenant, Nine Inch Nails, Rammstein,
  Welle:Erdball; retro computer music (C64, Amiga) for the geek cruise.
- **Psychedelia and electronica:** Pink Floyd, The Doors, Donovan, Air, Aphex Twin, Shpongle.
- **Languages:** Swedish above all; Estonian (five years there: Genialistid, Bonzo, Pastacas,
  Metsatöll, Antonina), Finnish (Marko Haavisto & Poutahaukat, Eläkeläiset), German lyrics,
  Danish, Portuguese.
- **Work mode:** Satie, Jarrett's Köln Concert, Eno, Nils Frahm, ambient.
- **Banned:** Creedence Clearwater Revival and John Fogerty, apart from three hits.

## Playlists and what they are for

| Playlist | For |
| --- | --- |
| The divine we create | The most meaningful songs |
| Sacreligious, Rebellious | Fun mood music, mockery where it is deserved |
| Work mix | ~90 minutes of calm blocks for focused work |
| Break | A few minutes of forgotten favourites, regenerated each time |
| Calm afternoon | Long, non-disruptive music for a shared room, on shuffle |
| Estonia | Estonian favourites from 2007–2010 |
| Top artists | The old bulk playlist, cleaned |

Generated playlists keep their link when regenerated, so a printed QR code or a phone
Shortcut never goes stale. Links are in [music.json](music.json).

## Decks

A generated playlist is a deck, as in deck-building card games: drawn fresh from a pool
by fixed rules, so each one has its own character. Default length: **4 hours**, enough
for half a day or a car trip, short enough that chance still shapes each deck.

- Top artists (planned rules): every artist in the top set gets a card; the most played
  tracks get extra cards, growing with the square root of plays, so winners show up more
  without crowding out the rare ones.
- Skips count against a card: a play cut short (more than 10 s before its end) is a weak
  downvote for the track and its artist (`bin/skips`). Plays under 30 s are never logged;
  they show only as unexplained gaps between plays, which could also be pauses.
- Comment sheets: `bin/skips --sheet --since DATE` lists the plays by session, skips and
  gaps marked, with room after each line for CJ's comments
  (`private/music/comments-<date>.md`); the comments then go to the deck cards.
- Each deck gets a private card when it is built or rebuilt (`private/music/decks/<id>.md`,
  free text): intent, context, pool, weighting, times, length, plays seen, and CJ's comments
  as they come. A session can work on one deck from its card, the play log and the
  comments, without the history of the session that built it.
- Randomness goes into building the deck, not into playback: a deck is put in random
  order and played unshuffled, so the play history keeps a chronology that can be read.

## On the phone

A Shortcut can read this repository's `music.json` and offer the playlists as a menu:
Get Contents of URL (the raw file on GitHub), Get Dictionary Value `playlists`, Choose from
List by `name`, then Open URL with the chosen `url`.

## As linked data

`music.json` is also JSON-LD: plain JSON for Shortcuts and scripts, which ignore the
`@context`, and a small graph for tools that read it (254 triples, checked with pyld).

- Playlists are `schema:MusicPlaylist` nodes, named by their stable `id`.
- `artists` links the names used in the file to MusicBrainz (`mb:`), as `schema:MusicGroup`.
  Names stay plain strings elsewhere; this index is where they gain an identity.
- Terms without a schema.org match (strands, modes, recipes) fall back to this page.
- Planned: Wikidata links for public entities (places, languages), and private margin notes
  that refer to the same IDs from `private/` ([roadmap](roadmap.md)).

## Tools

In this repository: `bin/lastfm-export` (scrobbles to TSV), `bin/spotify` (playlists: export,
remove, resolve, fill), `bin/forgotten-favourites`, `bin/playlist-fit`, `bin/skips` (likely skips and votes from a
play log kept with `spotify recent`). In dotfiles: `qr`,
`musicfeed`. The music tools are planned to move to dotfiles ([roadmap](roadmap.md)).
