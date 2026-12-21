# week02/day07/invert_dict.py - Swap keys and values using a dict comprehension

status_codes = {200: "OK", 404: "Not Found", 500: "Server Error"}
inverted = {label: code for code, label in status_codes.items()}

assert inverted == {"OK": 200, "Not Found": 404, "Server Error": 500}
assert inverted["Not Found"] == 404
print(inverted)
