"""Wi-Fi router's one-line excuse — make.fun text entry.

Bounty slug: u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef
Cap: 200 characters. This draft: 125 characters.

Draft shape, following the GPS lesson (our GPS entry finished at
50.80%, rank 2178/4278, against a 77.91% winner — premise reports
lose to lived scenes): the router quits in first person, the
human's habit is counted (ninth reload of the same video, 3 a.m.),
and a bystander reacts — the neighbour's microwave was judging
it, and so was the router itself. An excuse with a witness.
"""

import os

ENTRY = (
    "I quit at 3 a.m. after your ninth reload of the same video "
    "\u2014 the neighbour's microwave was judging me, and frankly, "
    "so was I."
)


def get_entry():
    """Return the router's excuse exactly as judged: 125 of 200 chars."""
    return ENTRY


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(get_entry())


if __name__ == "__main__":
    main()
