import os

# Candidates brainstormed and mock-judged against the brief
# (believable > funny > tight, no alarm/traffic/oversleeping):
# 1. Cat sat on laptop at 8:58 and negotiated for the chair.
#    Believable, but cat-on-keyboard is a worn trope.
# 2. Coffee chose the white shirt; wardrobe emergency followed.
#    Lived and visual, punch is soft.
# 3. Laptop updated, restarted, and reflected on its choices.
#    Funny twist, but forced-update is nearly as worn as traffic.
# 4. Sat in the waiting room from 8:57, waving at a screen
#    that never waved back. Tight and believable, mild laugh.
# 5. Gave the whole update, muted, to the waiting-room screen.
#    Lived-in, but muted-on-a-call is itself a familiar trope.
# 6. Joined the wrong 9 a.m. call, introduced myself, stayed.
#    Fresher: specific unwanted knowledge (Q3 logistics) makes
#    it feel lived that morning, the embarrassment explains
#    staying, and the punch needs no explanation. Winner.
EXCUSE = (
    "Sorry, I joined the wrong 9 a.m. call, introduced myself, "
    "and stayed; I now know far too much about Q3 logistics."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 120, len(EXCUSE)
    assert "\n" not in EXCUSE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
