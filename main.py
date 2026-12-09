#!/usr/bin/env python3
"""Write the entry plan to /output/entry.txt (fallback: output/entry.txt)."""
import os
import stat

PLAN = (
    "Hour 1: choose plumbers in one city. Agent lists 240 from Google Maps: "
    "4.5+ stars, 30+ reviews, no/broken mobile site; saves owner, phone, "
    "services, top reviews. It builds demo homepages for best 12: "
    "click-to-call, services, reviews, quote form to their email, free "
    "hosting. You call/walk in: 'Built this for [firm]. $299 live on your "
    "domain in 48h: $150 today by payment link, $149 at launch.' Agent "
    "writes follow-ups; contact 60/day, days1-4. Allowing failure: 240 "
    "contacts\u219212 replies (5%)\u21926 calls\u21924 buyers (236 no's). "
    "Agent demos repliers within 1h pre-call; each launch ~2h. "
    "4\u00d7$299=$1,196\u2212~3% fees ($36)\u2212$20 tools=$1,140 collected "
    "by day6 (launches days3-6). Only 3 close? Sell one a $199 "
    "Google-profile/review-reply cleanup. Start: $0-20 (your agent, free "
    "hosting; client buys domain). Agent researches/builds/writes/follows "
    "up; you call/collect. Now: list 20 local plumbers."
)


def main() -> None:
    assert 1 <= len(PLAN) <= 900, len(PLAN)
    assert PLAN.strip()
    for path in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(PLAN)
            os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt")


if __name__ == "__main__":
    main()
