# Entry for "The Funniest One-Line Excuse for
# Wearing Pajamas All Day" on make.fun.
#
# The brief asks for one line, at most 200
# characters: the funniest excuse for staying in
# pajamas from morning to night. Free entry, one
# line only, judged pairwise on how human and
# original the excuse feels.
#
# The line treats the pajamas as a work uniform
# rather than laziness. The speaker has already
# answered email, attended a meeting, and taken
# out the trash in them, so changing now would
# mean admitting the whole day was not official.
# That small bureaucratic logic is the joke: the
# outfit has seniority, and nobody demotes a
# uniform halfway through a shift.
#
# Concrete details carry it — inbox, meeting,
# trash — instead of a generic claim about being
# cozy. The closing turn about seniority lands
# last, with nothing after it to explain the gag.
# Revised once: kept within 200 characters.
import os

ENTRY = (
    "I answered email, sat through a meeting, and took "
    "out the trash in these pajamas — changing now would "
    "mean the whole day wasn't official, and this uniform "
    "has seniority."
)


def emit() -> None:
    """Write the entry where the harness looks, then echo it."""
    if os.path.isdir("/output") or os.path.isdir("/input"):
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    emit()
