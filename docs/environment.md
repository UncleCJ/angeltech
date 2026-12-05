# Environment as support

Why the small tools here and in the dotfiles repository exist, and the ideas they rest on.
The short version: when attention, time sense or inner signals are unreliable, put the
support in the surroundings instead of relying on willpower. An occupational therapist
(arbetsterapeut) does the same when prescribing a timer or a whiteboard planner.

## Concepts

| Concept | Origin | The idea, briefly | Standing |
| --- | --- | --- | --- |
| Extended mind | Clark & Chalmers, "The Extended Mind" (1998) | A notebook that is reliably at hand and trusted can be part of remembering, not just an aid to it ("parity principle"; their example is Otto's notebook). | Philosophical thesis; much debated, but the practical point stands. |
| Distributed cognition | Hutchins, *Cognition in the Wild* (1995) | Thinking is spread over people, tools and routines; a ship is navigated by a crew with charts and instruments, not by one head. | Established research tradition. |
| Scaffolding | Wood, Bruner & Ross (1976); later Clark, Sterelny | Temporary or permanent structure that lets someone do what they could not do alone. Good scaffolding fits the person and can be adjusted. | Established in learning research; broadened in philosophy of mind. |
| Niche construction | Odling-Smee, Laland & Feldman (2003); "cognitive niche construction" (Clark) | Organisms shape their environment, which then shapes them. People arrange rooms, tools and habits that in turn make some thoughts and actions easier. | Established in evolutionary biology; the cognitive use is an extension. |
| Cognitive assistive aids (kognitiva hjälpmedel) | Swedish occupational therapy practice | Prescribed aids for time, planning and memory: visual timers, planners, reminders. | Established clinical practice. |
| Attention itself | The Hawthorne studies (1920s) | Workers' productivity rose whatever lighting change was made; attributed to being attended to. | Contested: later reanalyses find the effect much weaker than the legend. The modest lesson: taking an environment seriously can matter in itself. |

## How the tools map

| Need | Kind of aid | Tool |
| --- | --- | --- |
| Time passes unnoticed in focused work | Visual timer, break signal | `pomo` (dotfiles): pomodoro in the tmux status line |
| The body's needs go unnoticed (posture, eyes) | Reminder | `glasses` (dotfiles): nudge after a stretch of terminal work |
| Memory of weeks and months is jumbled | External memory | Journal and notes (private), indexes on the roadmap |
| Sound environment for work, breaks and company | Prepared environment | Playlists regenerated in place (`bin/spotify`, `bin/playlist-fit`); see [music.md](music.md) |
| Starting something takes effort | One-tap start | QR codes (`qr`, dotfiles) and phone Shortcuts for fixed playlist links |
| Reinforcement kept in sight | Prepared environment | Quote wallpapers; see [quotes.md](quotes.md) and [wallpapers.csv](wallpapers.csv) |
| Others (or Claude) can't see what happened | Shared context | `termfeed` and `musicfeed` (dotfiles): recent commands and listening, with each prompt |

## Lessons so far

- A break signal hidden in music did not work: a short station ID and a contrasting song
  disappeared into focused work. The signal probably has to come from outside the music.
- Proportions matter more than order when a playlist plays on shuffle.
- Shared spaces need shared music: what supports one person can disturb another.
- Small and adjustable beats ambitious: each aid does one job and can be dropped.
