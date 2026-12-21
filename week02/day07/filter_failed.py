# week02/day07/filter_failed.py - Extract failed QA test names with a list comprehension

results = [("login", True), ("checkout", False), ("search", True)]
failed = [name for name, passed in results if not passed]

assert failed == ["checkout"]
print(failed)
