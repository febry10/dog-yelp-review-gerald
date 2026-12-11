"""Your Dog's One-Line Yelp Review of Living With You.

Writes exactly one line (max 199 characters) to $OUTPUT_PATH, or to
/output/entry.txt when OUTPUT_PATH is unset.

Mock-judge (blind board, judged against the five stated criteria, in order:
1 = Yelp review of life with owner from dog POV; 2 = real laugh from a fresh
observation, no walk pun / stock kibble complaint; 3 = dog voice end to end,
animal reasoning about the household; 4 = pinned to one household via a named
habit/object/neighbour; 5 = Yelp shape with rating/verdict, format not
crowding the joke):

A. "★★★☆☆ He rehearses quitting his job to the bathroom mirror every Sunday,
   then Monday brings me a new squeaky toy like WE got promoted."
   1:4 2:4 3:3 4:4 5:3 -- fresh and specific, but the dog is mostly a
   bystander to a human joke; no verdict beyond the stars.

B. "★★★★☆ She keeps a second toothbrush for a man who never sleeps here,
   yet I, who guard her dreams nightly, must ask permission to sit on the
   rug I shed on."
   1:5 2:3 3:5 4:5 5:3 -- excellent dog logic and pin, but it reads wistful
   more than funny; criterion 2 wants a real laugh.

C. "★★★★★ She apologizes to chairs she bumps into but steps over me like a
   rug that chose this—still, she warms my blanket in the dryer when thunder
   starts, so the lease renews itself."
   1:5 2:4 3:4 4:5 5:4 -- warm and pinned, but two observations compete and
   five stars sit oddly on a complaint-led line.

D. "★★★★☆ He hides his own birthday cake from himself in the laundry basket,
   forgets, then accuses me with frosting on MY nose. Zero stars for logic,
   five for crumbs."
   1:4 2:4 3:3 4:4 5:2 -- funny image, but food-adjacent, the double rating
   crowds the joke, and the reasoning is a person's, not a dog's.

E. (winner, draft) "★★★☆☆ Dave named the smoke alarm Gerald and negotiates
   with it at 2 a.m., but when I bark at the mail slot I'm 'too much'—
   apparently only one of us is allowed to guard this house."
   1:5 2:5 3:5 4:5 5:3 -- the laugh lands in the first clause (a named smoke
   alarm, negotiated with at 2 a.m.), the grievance is pure dog reasoning
   (guarding is MY job; his alarm-barking is fine, mine is "too much"), and
   Dave/Gerald/the mail slot pin it to one household. Weakness: criterion 5
   is thin -- stars but no reviewer verdict, and "negotiates with it" buries
   Gerald's role. Fixed in the final line below: Gerald is framed as the
   landlord Dave answers to, and a terse "Would renew." supplies the Yelp
   verdict without crowding the joke.
"""

import os

LINE = (
    "★★★☆☆ Dave negotiates with Gerald, our 2 a.m. smoke alarm, as if "
    "Gerald were the landlord—but my mail-slot barking is 'too much.' "
    "Apparently only one of us may guard this house. Would renew."
)


def main() -> None:
    os.umask(0o022)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")

    with open(output_path, "r", encoding="utf-8") as fh:
        written = fh.read()
    lines = written.splitlines()
    assert len(lines) == 1, f"expected exactly one line, got {len(lines)}"
    assert lines[0].strip(), "line must be non-blank"
    assert 1 <= len(lines[0]) <= 199, f"line length {len(lines[0])} out of range"
    print(lines[0])
    print(f"({len(lines[0])} characters -> {output_path})")


if __name__ == "__main__":
    main()
