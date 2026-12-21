# week02/day07/control_and_comps.py — Comprehensions & FizzBuzz variants
# --- PART A: Rewrite Loops as Comprehensions ---
raw_prices = [" $12.50 ", "$-5.00", " $40.00 ", " $0.00 ", " $9.99 "]
# 1. Clean & keep only positive floats
clean_prices = [
    float(p.strip().replace("$", ""))
    for p in raw_prices
    if float(p.strip().replace("$", "")) > 0
]
assert clean_prices == [12.5, 40.0, 9.99]
# 2. Dict comprehension: map model names to character lengths
models = ["gpt-4o", "claude-3.5", "llama-3"]
model_lengths = {m: len(m) for m in models}
assert model_lengths == {"gpt-4o": 6, "claude-3.5": 10, "llama-3": 7}
# 3. Set comprehension: unique lowercase domains from emails
emails = ["A@Corp.com", "b@corp.com", "c@AI.io"]
domains = {e.split("@")[1].lower() for e in emails}
assert domains == {"corp.com", "ai.io"}
# 4. Flatten a 2D list of document chunks into 1D
pages = [["p1_c1", "p1_c2"], ["p2_c1"]]
all_chunks = [chunk for page in pages for chunk in page]
assert all_chunks == ["p1_c1", "p1_c2", "p2_c1"]
# --- PART B: FizzBuzz Variants (1 to 15) ---
# Variant 1: Classic if/elif/else loop
fb_classic = []
for n in range(1, 16):
    if n % 15 == 0:
        fb_classic.append("FizzBuzz")
    elif n % 3 == 0:
        fb_classic.append("Fizz")
    elif n % 5 == 0:
        fb_classic.append("Buzz")
    else:
        fb_classic.append(str(n))
# Variant 2: Single list comprehension
fb_comp = [
    "FizzBuzz"
    if n % 15 == 0
    else "Fizz"
    if n % 3 == 0
    else "Buzz"
    if n % 5 == 0
    else str(n)
    for n in range(1, 16)
]
assert fb_classic == fb_comp
# Variant 3: Extensible rule-based FizzBuzzBazz (adds 7 -> "Bazz")
rules = [(3, "Fizz"), (5, "Buzz"), (7, "Bazz")]
fb_ext = []
for n in range(1, 22):
    label = "".join(word for div, word in rules if n % div == 0)
    fb_ext.append(label or str(n))
assert fb_ext[14] == "FizzBuzz"  # n = 15 (index 14)
assert fb_ext[20] == "FizzBazz"  # n = 21 (index 20)
print("All Day 7 comprehensions and 3 FizzBuzz variants PASSED!")
