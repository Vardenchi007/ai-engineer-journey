# week02/day08/utils.py — Reusable 10-function utility library
def normalize_text(text):
    """Trim whitespace and collapse internal spaces to single spaces."""
    return " ".join(text.strip().split())


def slugify(title):
    """Convert a title into a URL-safe lowercase hyphenated slug."""
    return normalize_text(title).lower().replace(" ", "-")


def safe_divide(numerator, denominator, default=0.0):
    """Divide two numbers, returning default if denominator is zero."""
    return default if denominator == 0 else numerator / denominator


def clamp(value, low, high):
    """Restrict a numeric value to stay within [low, high]."""
    return max(low, min(value, high))


def average(*nums):
    """Compute the arithmetic mean of any number of positional numeric args."""
    return safe_divide(sum(nums), len(nums))


def format_tag(label, **attrs):
    """Format a key-value metadata string from arbitrary keyword attributes."""
    pairs = [f"{k}={v}" for k, v in sorted(attrs.items())]
    return f"[{label}] " + " ".join(pairs) if pairs else f"[{label}]"


def mask_email(email):
    """Mask all but the first two characters of an email's local part."""
    local, domain = email.strip().split("@")
    visible = local[:2]
    return f"{visible}{'*' * max(1, len(local) - 2)}@{domain}"


def chunk_list(items, size):
    """Split a list into consecutive sublists of at most `size` elements."""
    if size <= 0:
        return []
    return [items[i : i + size] for i in range(0, len(items), size)]


def sort_records(records, key_name, reverse=False):
    """Higher-order helper sorting a list of dicts by a given field name."""
    return sorted(records, key=lambda r: r[key_name], reverse=reverse)


def apply_pipeline(value, *funcs):
    """Higher-order function applying a sequence of single-arg transforms."""
    result = value
    for fn in funcs:
        result = fn(result)
    return result


def truncate(text, max_len=20, suffix="..."):
    """Truncate text to max_len characters, appending suffix if trimmed."""
    if len(text) <= max_len:
        return text
    if max_len <= len(suffix):
        return suffix[:max_len]
    return text[: max_len - len(suffix)] + suffix


def filter_by(records, predicate):
    """Return records for which predicate(record) evaluates to True."""
    return [r for r in records if predicate(r)]


def make_multiplier(factor):
    """Return a function that multiplies its input by factor."""

    def multiply(x):
        return x * factor

    return multiply


if __name__ == "__main__":
    assert normalize_text(" hello world ") == "hello world"
    assert slugify(" AI Agent Lab ") == "ai-agent-lab"
    assert safe_divide(10, 0, default=-1) == -1
    assert clamp(150, 0, 100) == 100
    assert average(10, 20, 30) == 20.0
    assert format_tag("LLM", model="gpt-4o", temp=0) == "[LLM] model=gpt-4o temp=0"
    assert mask_email("manish@example.com") == "ma****@example.com"
    assert chunk_list([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]
    rows = [{"n": "b", "s": 2}, {"n": "a", "s": 9}]
    assert sort_records(rows, "s", reverse=True)[0]["n"] == "a"
    assert apply_pipeline(" Hi AI ", normalize_text, str.lower) == "hi ai"
    # Day 8 homework checks
    assert truncate("AI Engineering Textbook", 10) == "AI Engi..."
    assert truncate("Short", 10) == "Short"
    assert truncate("Hello", 2) == ".."

    sample_expenses = [{"amt": 5}, {"amt": 50}]
    assert len(filter_by(sample_expenses, lambda r: r["amt"] >= 20)) == 1

    triple = make_multiplier(3)
    assert triple(7) == 21

    print("All 10 utility functions + 3 homework checks PASSED!")

    print("All 10 utility functions PASSED!")
