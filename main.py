"""Funniest One-Line AI Business Idea - make.fun entry.

The business: renting AI managers to supervise a customer's
AI agents. The managers subcontract everything back to the
agents they supervise - at a markup. The premise is the joke:
multi-agent orchestration is sold as oversight and control,
but the layer in the middle delegates to the same agents
underneath and charges for the pass-through. The revenue
model arrives in the last three words, where it reframes the
useless loop as a profitable one.

Gates enforced before anything is written:
- non-empty, and not only whitespace
- exactly one visible line: no newline, carriage return,
  Unicode line or paragraph separators (U+2028, U+2029), and
  no C0/C1 control characters (tab excepted)
- no zero-width or format characters that render as nothing
- between 1 and 120 characters, encodable as UTF-8, and no links
- reads as a real AI business in the first five words
  ("We rent AI managers"), names the supervised AI agents,
  and lands the markup twist at the close

Writes the line plus a trailing newline to entry.txt inside
$MAKEFUN_OUTPUT_DIR (or /output when unset), creating the
directory. Deterministic: no network, no randomness, no clock.
"""

import os
import sys

LINE = (
    "We rent AI managers to supervise your AI agents \u2014 they "
    "subcontract everything back to them, at a markup."
)

MAX_CHARS = 120

FORBIDDEN_CHARS = {
    "\u2028": "Unicode line separator U+2028",
    "\u2029": "Unicode paragraph separator U+2029",
    "\u200b": "zero-width space U+200B",
    "\u200c": "zero-width non-joiner U+200C",
    "\u200d": "zero-width joiner U+200D",
    "\u2060": "word joiner U+2060 (zero-width)",
    "\u180e": "Mongolian vowel separator U+180E (zero-width)",
    "\ufeff": "zero-width no-break space / BOM U+FEFF",
}


def _is_control(ch):
    """True for C0/C1 control characters and DEL, tab excepted."""
    if ch == "\t":
        return False
    return ord(ch) < 0x20 or 0x7F <= ord(ch) <= 0x9F


def check_shape(line):
    """Return None when the line's shape passes, else the reason."""
    if not line:
        return "line is empty"
    if not line.strip():
        return "line is only whitespace"
    if line != line.strip():
        return "line has padded whitespace"
    if "\n" in line or "\r" in line:
        return "line contains a newline or carriage return"
    for ch in line:
        if ch in FORBIDDEN_CHARS:
            return f"line contains {FORBIDDEN_CHARS[ch]}"
        if _is_control(ch):
            return f"line contains control character U+{ord(ch):04X}"
    if len(line) > MAX_CHARS:
        return f"line is {len(line)} chars, over the {MAX_CHARS}-char gate"
    if "http" in line or "www." in line:
        return "line must carry no links"
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        return f"line is not encodable as UTF-8: {exc}"
    return None


def check_content(line):
    """The brief's business gates: rental offer, agents, markup close."""
    if not line.startswith("We rent AI managers"):
        return "line must open as a rental business: We rent AI managers"
    if "your AI agents" not in line:
        return "line must name the supervised AI agents"
    if "subcontract everything back to them" not in line:
        return "line must carry the subcontracting loop"
    if not line.endswith("at a markup."):
        return "line must land the markup twist at the close"
    return None


def check_line(line):
    """Return None when the line passes every gate, else the reason."""
    return check_shape(line) or check_content(line)


def main():
    line = " ".join(LINE.split())
    reason = check_line(line)
    if reason is not None:
        print(f"gate failure: {reason}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(f"wrote {path} ({len(line)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
