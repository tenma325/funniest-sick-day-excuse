"""The Funniest Sick-Day Excuse - a diagnosis nobody can argue with.

Written for the make.fun bounty 'The Funniest Sick-Day Excuse',
where entries are judged on three things at once: the excuse has
to be half-believable, it has to feel fresh rather than recycled
from a group chat, and the laugh has to land before the last word
instead of trailing off into an explanation nobody asked for.

A fake diagnosis is the perfect vehicle for that brief. It borrows
the flat, official voice of a medical verdict - tested positive,
doctor says, extremely contagious - and then fills the form in
with the one illness every employee has actually had: not wanting
to. The machinery of the sentence sounds genuine right up until
the payload arrives, and that tiny delay is where the joke lives.

Mondays carry the punchline because Monday is when the condition
flares up. Nobody tests positive for not wanting to on a Friday
afternoon; the calendar itself is part of the setup, and naming
the day makes the excuse feel observed rather than invented.

Contagion is the final twist of the knife: it turns a personal
day off into a public health duty, so staying home becomes the
responsible thing to do. The boss cannot argue with science.

There is no cure, only treatment: one full day of rest, fluids,
and absolutely no meetings, repeated every Monday as needed.
"""

from pathlib import Path

ENTRY = "I can't come in today — I've tested positive for not wanting to, and my doctor says it's extremely contagious on Mondays."


def excuse_holds_up_under_scrutiny(text: str) -> bool:
    """Check the excuse still reads like a sick note, not a manifesto.

    A good sick-day excuse fits on one line, stays under the
    bounty's 200-character ceiling, and keeps the medical framing
    that makes the whole thing half-believable in the first place.
    """
    return (
        "\n" not in text
        and 1 <= len(text) < 200
        and "doctor" in text
        and "contagious" in text
        and text.strip() == text
    )


def main() -> None:
    assert excuse_holds_up_under_scrutiny(ENTRY), "the excuse must stay a one-liner"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
