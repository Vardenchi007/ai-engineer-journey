# week02/day06/parse_log.py - Extract username and integer latency from a log line

raw = " [2026-12-12] USER=manish | LATENCY=142ms "

user_part, latency_part = raw.strip().split("|")
user = user_part.split("=")[1].strip()
latency_ms = int(latency_part.split("=")[1].strip().removesuffix("ms"))

assert (user, latency_ms) == ("manish", 142)
print(f"user={user}, latency_ms={latency_ms}")
