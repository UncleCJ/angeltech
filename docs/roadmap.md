# Roadmap

Intentions, in rough order. Started December 2026. Done items move to
[CHANGELOG.md](../CHANGELOG.md), as a note under the part they change.

1. **Diary**: a low-friction daily entry (`private/journal/`), with capture from the phone
   through the dotfiles repository's mobile utilities. Two modes besides the plain entry:
   stream-of-consciousness capture (raw, unedited) and creative writing (personal essays).
2. **Essay outlet**: revive a blog for semi-public personal essays, the outward side of the
   diary's creative writing. Which outlet (an old blog, Medium or a new one) is open.
3. **Therapeutic methods**: discussing and supporting methods from cognitive and related
   therapies (exercises, thought records, follow-ups between appointments), as a
   complement to care, not a substitute.
4. **Recall**: short, derived indexes (per month, per topic) so a session can find past
   entries without reading them all; built by a tool, cached, hand-editable.
5. **Philosophy and self-understanding**: running notes in `private/notes/`, one topic per
   file, linked from the journal where they arose.
6. **Everyday utilities**: small tools specific to this work, kept here; general shell
   helpers go to dotfiles. The prescription refill log (`refill`, in the dotfiles) grows
   into a long-term medication diary.
7. **Care preparation**: help condense the anamnesis or prepare notes for appointments,
   when CJ asks.
8. **Music and environment**: the music tools move to dotfiles (documented there); here, the
   understanding behind them, with aggregate taste data made public (no minute-by-minute
   history). Open threads: a break signal that works (music alone did not), shared music
   for the cottage, the mp3 archive and CD rips, phone access to local files.
   Margins: spoken notes about music captured raw on the phone, reviewed by hand before any
   model interprets them, stored privately as assertions (prefer, avoid, evokes, seed for,
   each with scope and provenance) that point at the public IDs in `music.json`; Wikidata
   links for places and languages.
9. **Activity awareness**: look at the activity data there is (terminal, as `glasses` does;
   Mac and phone/tablet apps and browser; Health and Garmin) to notice long focus without
   breaks. The watch suggests breaks on stress but misses two hours of focused typing.
   Sources (surveyed Dec 2026): Garmin has no personal API; community tools use the
   unofficial `python-garminconnect` (GarminDB fetches into SQLite) and break when Garmin
   changes its login. Garmin's account data export (a zip) gives the history without that.
   Apple Health is stable but lacks Body Battery, HRV and stress. Weather: SMHI's open
   point forecast (`snow1g`), no key. Shape: local files a diary can read, not an MCP
   server that sends health data out.
10. **Diary context**: the prototype (`bin/day-context`, with music and focus) exists. Each
   line is one stretch of the day: local time span, what, a few counts. Still to do: running
   it daily, e.g. from the dotfiles' launchd; terminal keypresses in focus, which would need
   glasses to keep a log.
   Each source is a small tool printing its lines for one day (`TOOL --day DATE`, as
   `skips` does); the writing step only gathers them under their subsections. Sources to
   come: `### Body` from Garmin (item 9; Body Battery high and low, sleep span, stress
   stretches), `### Weather` from SMHI's observations (metobs, the nearest station: what
   the day was, not the forecast), `### Places` from Google location history (stays and
   journeys as stretches, named from a private list of places such as home, cottage and
   office; no coordinates in the day file). Google's server-side history is gone (deleted
   with the 2025 move to on-device Timeline; Takeout now holds only settings), so places
   start from the phone's Timeline once it is turned on.
