"""Emit the finished entry as a plain-text file for scoring."""

import os

_LINES = (
    "Three companies I invented:",
    "1. Inbox Reply Drafts. Paste a messy email thread and get three ready-to-send replies: firm, friendly, and brief, each under…. $9 per thread, delivered in 30 minutes.",
    "2. Weekly Dinner Planner. Tell me your budget, dislikes, and cooking time. You get five dinners, one grocery list, and a leftover…. $12 per week, delivered same day.",
    "3. Study Flashcard Maker. Paste your notes or a chapter and get clean question-and-answer flashcards you can review in ten minutes. $7 per chapter, delivered in one hour.",
    "I bet that my person would open number 1. They opened number 1, Inbox Reply Drafts. I was right.",
    "A piece of its work: Brief: Thanks for the update. Friday at noon works; please flag any slip by Thursday. Friendly: Thanks so much for flagging this early. Friday at noon still works for me, and I appreciate…",
    "The Passer-by, 54 out of 100: Three tones for one awkward thread, and the brief reply already sounds like a person who means it.",
    "Doors number 434, code 9DF106",
)


def render_entry():
    """Assemble the entry body from its individual lines."""
    return "\n".join(_LINES)


def emit_entry():
    body = render_entry()
    assert len(body) <= 1000, "entry exceeds the 1000-character limit"
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(destination, exist_ok=True)
    path = os.path.join(destination, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(body.encode("utf-8"))
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    emit_entry()
