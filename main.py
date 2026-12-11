"""Your Dog's One-Line Yelp Review of Living With You — entry program.

Writes one single-line review to /output/entry.txt. Zero dependencies.
"""

import os

# Rating, complaint, and the thing it keeps coming back for: the
# badly hidden pills make all cheese suspect, but the thunderstorm
# blanket fort — with the owner crawling in first — earns the return
# visit. Verified locally: 156 characters, 166 UTF-8 bytes, one line.
REVIEW = (
    "★★★★☆ He hides pills in cheese so badly I now inspect all cheese, "
    "but in thunderstorms he builds a blanket fort and crawls in first. "
    "Would panic here again."
)


def main() -> None:
    # Gate guard: fail loudly rather than emit an invalid entry.
    assert 1 <= len(REVIEW) <= 199, "entry must be 1-199 characters"
    assert "\n" not in REVIEW and REVIEW.strip(), "entry must be one real line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
