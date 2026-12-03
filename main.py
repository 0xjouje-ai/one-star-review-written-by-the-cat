# SPDX-License-Identifier: MIT
"""One-star review, written by the cat.

Writes a single short one-star review, in the voice of a house cat
reviewing its owner's work-from-home setup, to /output/entry.txt.
The review is 128 characters, about 20 words: a clear feline grievance
with a punchline, on subject (cat, owner, home office).
"""

import os

REVIEW = (
    "One star. He hogs the warm chair all day, calls my keyboard walks "
    "'unprofessional,' and still expects purrs. I pay rent in mice."
)

MAX_CHARS = 130


def main() -> None:
    review = REVIEW.strip()
    # Sealed gate: 1-130 chars, non-whitespace, one review only.
    assert 1 <= len(review) <= MAX_CHARS, f"entry is {len(review)} chars"
    assert review.startswith("One star."), "entry lost its one-star rating"
    assert "mice" in review, "entry lost the cat's punchline"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(review)


if __name__ == "__main__":
    main()
