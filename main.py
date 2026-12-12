import os

LETTER = """Priya,

I keep rereading the message where I sent you that coin. "Just $238, watch." That was your textbook money for next term, and you trusted my voice, not the chart. Now you're awake at 2 a.m. doing sums I should be doing.

I'm sorry. I lost $171 the same way last year, borrowing a stranger's certainty and calling it research. The lesson I kept: never lend someone your conviction. If I can't explain the downside in one sentence, I don't get to sound sure.

You don't owe me a brave face, and you don't have to sell or hold to make me feel better. Sunday I'm bringing dosas to yours. We'll read what we actually bought, together, slowly.

— Sam
"""


def resolve_output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "/output"


def validate_letter(text):
    assert text.strip(), "letter must not be blank"
    assert 1 <= len(text) <= 700, "letter must fit the 700 character cap"
    assert text.count("\n\n") >= 3, "letter needs greeting, body and sign-off"
    return text


def main():
    validate_letter(LETTER)
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LETTER)


if __name__ == "__main__":
    main()
