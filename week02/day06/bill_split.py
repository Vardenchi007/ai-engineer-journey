# week02/day06/bill_split.py - Interactive tip and split calculator

bill = float(input("Bill amount ($): "))
tip_percent = float(input("Tip percentage (%): "))
diners = int(input("Number of diners: "))

total = bill * (1 + tip_percent / 100)
per_person = total / diners

print(f"${per_person:.2f} per person")
