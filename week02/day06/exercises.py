# week02/day06/exercises.py — 15 string & number exercises with QA assertions
# 1. Basic arithmetic: floor division & modulo
ex1_quotient, ex1_remainder = 17 // 5, 17 % 5
assert (ex1_quotient, ex1_remainder) == (3, 2)
# 2. Power operator: 2 to the 10th power
ex2 = 2**10
assert ex2 == 1024
# 3. Temperature conversion: 25C to Fahrenheit (C * 9/5 + 32)
ex3 = 25 * 9 / 5 + 32
assert ex3 == 77.0
# 4. Rounding float division to 2 decimal places
ex4 = round(100 / 3, 2)
assert ex4 == 33.33
# 5. Type casting string price to float and adding 18% GST
ex5 = round(float("250.00") * 1.18, 2)
assert ex5 == 295.0
# 6. Strip whitespace and normalize email to lowercase
ex6 = " Manish.QA@Example.COM \n".strip().lower()
assert ex6 == "manish.qa@example.com"
# 7. Extract username before '@' using split
ex7 = ex6.split("@")[0]
assert ex7 == "manish.qa"
# 8. String slicing: extract "ENGINEER" from "AI_ENGINEER_2026"
tag = "AI_ENGINEER_2026"
ex8 = tag[3:11]
assert ex8 == "ENGINEER"
# 9. Reverse a string using slice step -1
ex9 = "PYTHON"[::-1]
assert ex9 == "NOHTYP"
# 10. Replace underscores with hyphens and lowercase
ex10 = "Prompt_Engineering_Lab".replace("_", "-").lower()
assert ex10 == "prompt-engineering-lab"
# 11. Count occurrences of a substring (case-insensitive)
log_line = "ERROR: timeout; error: retry failed; INFO: recovered"
ex11 = log_line.lower().count("error")
assert ex11 == 2
# 12. Check file extension safely
filename = "quarterly_report.PDF"
ex12 = filename.lower().endswith(".pdf")
assert ex12 is True
# 13. Join a list of tags into a comma-separated string
ex13 = ", ".join(["python", "rag", "aws"])
assert ex13 == "python, rag, aws"
# 14. Format currency with thousands separator and 2 decimals
ex14 = f"${12345.6:,.2f}"
assert ex14 == "$12,345.60"
# 15. Interactive-style parsing: extract int from "Days: 150"
ex15 = int(["Days", " 150"][1].strip())
assert ex15 == 150
print("All 15 Day 6 exercises PASSED!")
