"""
From Session 1 — "An agent wrote this. Is it right?"

This is the exact function shown in class. It looks correct, runs without
error, and returns a plausible number. It is still wrong. If you weren't
in the room for the reveal, trace it by hand before reading further:
what does discount_percent(100, 80) return, and what SHOULD it return?
"""


def discount_percent(original, sale):
    """Return the percentage discount from
       original price to sale price."""
    return round((original - sale) / sale * 100, 1)


if __name__ == "__main__":
    print(discount_percent(100, 80))
