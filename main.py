"""Fern's one-line review of her owner.

The fern speaks for herself: she counts her own source file and
weaves the numbers into her review. No repots were harmed.
"""

from pathlib import Path


def count_source(path):
    """Count lines, TODOs, comments and functions in a source file."""
    text = Path(path).read_text(encoding="utf-8")
    lines = text.splitlines()
    total = len(lines)
    todos = sum(1 for line in lines if "TODO" in line.upper())
    comments = sum(1 for line in lines if line.strip().startswith("#"))
    functions = sum(1 for line in lines if line.strip().startswith("def "))
    return {"lines": total, "todos": todos, "comments": comments, "functions": functions}


def build_review(stats):
    """Assemble Fern's one-line review from her own numbers."""
    return (
        f"I've been root-bound in this same pot since 2024 -- {stats['lines']} lines, "
        f"{stats['functions']} functions, zero repots -- sipping his leftover coffee "
        f"while he buys a new monstera every payday and still calls me 'low-maintenance'."
    )


def main():
    stats = count_source(__file__)
    review = build_review(stats)
    assert "\n" not in review, "review must be exactly one line"
    assert review.strip(), "review must not be empty"
    print(review)
    print(
        f"lines={stats['lines']} todos={stats['todos']} "
        f"comments={stats['comments']} functions={stats['functions']}"
    )


if __name__ == "__main__":
    main()
