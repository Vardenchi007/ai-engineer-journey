## Day 4 main branch update
import sys

learner_name = "Future AI Engineer"
current_day = 1
total_days = 150
days_remaining = total_days - current_day
progress_pct = (current_day / total_days) * 100

greeting = f"Hello, {learner_name}! Welcome to Day {current_day} of {total_days}."
status = f"Python {sys.version.split()[0]} ready. {days_remaining} days left ({progress_pct: .2f}%)"

print(greeting)
print(status)
