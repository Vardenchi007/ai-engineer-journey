# week02/day07/password_guard.py - Interactive 3-attempt password guard

secret = "ai-2026"
max_attempts = 3
attempts = 0

while attempts < max_attempts:
    guess = input(f"Enter password (attempt {attempts + 1}/{max_attempts}): ")
    attempts += 1
    if guess == secret:
        print("Access granted")
        break
    print("Incorrect password.")
else:
    print("Account locked")
