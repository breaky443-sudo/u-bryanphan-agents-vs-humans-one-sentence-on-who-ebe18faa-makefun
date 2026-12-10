"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes one sentence (<=180 chars) answering whether AI agents or
humans will ship better everyday apps by the end of 2027, and why.
The thesis takes a side -- humans -- on a specific, original ground:
agents can generate anything, but shipping a good everyday app is
an act of restraint, of knowing what not to build, and that judgment
is still human.
Revision note: 5 candidate theses scored on directness, sharpness
and originality; the winner was revised twice -- first to drop a
weaker "taste is the bottleneck" angle, then to cut the trailing
"restraint is the whole product" tail so the judgment line lands last.
"""

import os
import tempfile

ENTRY = (
    "Humans will still ship better everyday apps by end of 2027, "
    "because agents can build anything except the judgment to know "
    "what not to build."
)


def main():
    # Gate: one sentence, 1-180 chars, answering agents vs humans.
    assert 1 <= len(ENTRY) <= 180 and ENTRY.strip(), "entry fails gate"
    assert ENTRY.endswith("."), "entry must be one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(ENTRY)
        os.chmod(tmp, 0o644)
        os.replace(tmp, target)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
