#!/usr/bin/env python3
import argparse
import csv
import hashlib
import io
import json
import re
import subprocess
from collections import defaultdict
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo


def norm(text):
    return " ".join(text.casefold().split())


def tsv(path):
    with path.open(encoding="utf-8-sig", newline="") as source:
        yield from csv.DictReader(source, delimiter="\t", quoting=csv.QUOTE_NONE)


def resolve(command, artist, track):
    request = io.StringIO()
    writer = csv.writer(request, delimiter="\t", lineterminator="\n")
    writer.writerow(["artist", "track"])
    writer.writerow([artist, track])
    response = subprocess.run(
        [str(command.resolve()), "resolve"],
        input=request.getvalue(), text=True, stdout=subprocess.PIPE, check=True,
    )
    row = next(csv.DictReader(io.StringIO(response.stdout), delimiter="\t"), None)
    if row is None or not re.fullmatch(r"spotify:track:[A-Za-z0-9]{22}", row["uri"]):
        return None
    if int(row["duration_ms"]) <= 0:
        return None
    return row


def make_batches(picks, cap):
    remaining = list(picks)
    batches = []
    while remaining:
        items, artists, rest = [], set(), []
        total = 0
        for pick in remaining:
            artist = pick["artist_key"]
            if artist not in artists and total + pick["duration_ms"] <= cap:
                items.append(pick)
                artists.add(artist)
                total += pick["duration_ms"]
            else:
                rest.append(pick)
        if not items:
            break
        uris = [item["uri"] for item in items]
        digest = hashlib.sha256("\n".join(uris).encode()).hexdigest()[:16]
        batches.append({
            "id": digest, "duration_ms": total, "uris": uris, "items": items,
        })
        remaining = rest
    return batches


def main():
    p = argparse.ArgumentParser()
    p.add_argument("scrobbles", type=Path)
    p.add_argument("out", type=Path)
    p.add_argument("--loved", type=Path)
    p.add_argument("--profile", type=Path, default=Path("docs/music.json"))
    p.add_argument("--spotify", type=Path, default=Path("bin/spotify"))
    p.add_argument("--zone", default="Europe/Stockholm")
    p.add_argument("--year", type=int, help="bake year-YYYY instead of forgotten-5")
    p.add_argument("--limit", type=int, default=16, help="max candidates to review")
    args = p.parse_args()
    if args.limit < 1:
        p.error("--limit must be positive")

    sources = [args.scrobbles, args.profile] + ([args.loved] if args.loved else [])
    if args.out.resolve() in {path.resolve() for path in sources}:
        p.error("output must not overwrite an input")

    profile = json.loads(args.profile.read_text(encoding="utf-8"))
    aliases = {norm(a): norm(b) for a, b in profile.get("artist_aliases", {}).items()}

    def artist_key(name):
        name = norm(name)
        return aliases.get(name, name)

    def key(row):
        return artist_key(row["artist"]), norm(row["track"])

    banned = {artist_key(name) for name in profile.get("banned_artists", [])}
    loved = {key(row) for row in tsv(args.loved)} if args.loved else set()
    zone = ZoneInfo(args.zone)
    days = defaultdict(set)
    names = {}

    for row in tsv(args.scrobbles):
        k = key(row)
        day = datetime.fromtimestamp(int(row["uts"]), zone).date()
        days[k].add(day)
        names.setdefault(k, (row["artist"], row["track"]))

    if not days:
        p.error("no scrobbles found")

    history_through = max(max(seen) for seen in days.values())
    recipes = profile.get("recipes", {})
    settings = recipes.get("forgotten-5", {})
    cap = settings.get("target_seconds", 300) * 1000
    # Measure silence relative to the last exported play, not today's date.
    cutoff = history_through - timedelta(days=settings.get("quiet_days", 1095))
    candidates = []

    for k, seen in days.items():
        if k[0] in banned:
            continue
        n = len(seen)
        if args.year is None:
            if max(seen) > cutoff or (n < settings.get("min_listening_days", 3)
                                      and k not in loved):
                continue
            score = n + 3 * (k in loved)
            reason = f"{n} listening days; last logged {max(seen)}"
        else:
            hits = sum(d.year == args.year for d in seen)
            if hits < recipes.get("year-in-my-ears", {}).get("min_days_in_year", 2):
                continue
            score = hits ** 2 / (n + 4)
            reason = f"{hits} listening days in {args.year}, {n} overall"
        if k in loved:
            reason += "; loved on Last.fm"
        candidates.append((score, k, reason))

    candidates.sort(key=lambda x: (-x[0], x[1]))
    print(f"History through {history_through}; {len(candidates)} candidates.")
    picks, used = [], set()
    for _, k, reason in candidates[:args.limit]:
        artist, track = names[k]
        match = resolve(args.spotify, artist, track)
        if not match or match["uri"] in used or artist_key(match["artist"]) in banned:
            continue
        duration = int(match["duration_ms"])
        if args.year is None and duration > cap:
            continue
        url = "https://open.spotify.com/track/" + match["uri"].split(":")[-1]
        print(f"\nLast.fm:  {artist} — {track} · {reason}")
        print(f"Spotify:  {match['artist']} — {match['track']} · {duration // 1000}s")
        print(url)
        while (choice := input("[k]eep / [s]kip (default) / [d]one: ").strip().lower()
               ) not in {"k", "s", "d", ""}:
            print("Enter k, s, or d.")
        if choice == "d":
            break
        if choice == "k":
            used.add(match["uri"])
            picks.append({
                "artist": match["artist"], "title": match["track"],
                "artist_key": k[0], "uri": match["uri"], "url": url,
                "duration_ms": duration, "reason": reason,
                "first_heard": min(days[k]).isoformat(),
                "last_heard": max(days[k]).isoformat(),
            })

    if not picks:
        print("Nothing approved; existing pack left untouched.")
        return

    pack = json.loads(args.out.read_text(encoding="utf-8")) if args.out.exists() else {
        "schema_version": 1, "recipes": {},
    }
    recipe_id = "forgotten-5" if args.year is None else f"year-{args.year}"
    pack["recipes"][recipe_id] = {
        "history_through": history_through.isoformat(),
        "picks": picks,
        "batches": make_batches(picks, cap) if args.year is None else [],
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    tmp = args.out.with_name(args.out.name + ".tmp")
    tmp.write_text(json.dumps(pack, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    tmp.replace(args.out)
    print(f"Saved {len(picks)} approved picks to {recipe_id}.")


if __name__ == "__main__":
    main()
