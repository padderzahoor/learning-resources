# --- SECTION 1: SIMPLE PROBLEMS ---

# 1
daily_sales = [1200, 1500, 900, 2100, 1800]
print("First:", daily_sales[0])
print("Last:", daily_sales[-1])

# 2
inventory = []
inventory.append("Laptop")
inventory.append("Mouse")
inventory.append("Keyboard")
print("Inventory:", inventory)

# 3
prices = [19.99, 29.99, 39.99]
prices[1] = 24.99
print("Updated Prices:", prices)

# 4
top_cities = ["Tokyo", "New York", "London"]
top_cities.insert(1, "Paris")
print("Top Cities:", top_cities)

# 5
database_config = ("localhost", 5432, "admin", "secret_pass")
print("Config items count:", len(database_config))

# 6
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
q1 = months[0:3]
print("Q1 Months:", q1)

# 7
user_ids = [101, 102, 103, 104, 105, 106, 107]
last_three = user_ids[-3:]
print("Last 3 Users:", last_three)

# 8
dept_a = ["Alice", "Bob"]
dept_b = ["Charlie", "David"]
all_employees = dept_a + dept_b
print("All Employees:", all_employees)

# 9
marker = ["="]
banner = marker * 20
print("Banner:", banner)

# 10
letters = ["a", "b", "c", "d", "e"]
reversed_letters = letters[::-1]
print("Reversed Sliced:", reversed_letters)

# 11
allowed_roles = ["admin", "editor", "viewer"]
role_input = input("Enter role: ")
print("Allowed:", role_input in allowed_roles)

# 12
transactions = ["CR", "DR", "DR", "CR", "DR", "CR", "CR"]
print("Credit Count:", transactions.count("CR"))

# 13
customer_queue = [501, 502, 503, 504]
print("Index of 503:", customer_queue.index(503))

# 14
rankings = [5, 4, 3, 2, 1]
rankings.reverse()
print("Reversed Rankings:", rankings)

# 15
scores = [88, 42, 95, 70, 61]
scores.sort()
print("Sorted Scores:", scores)


# --- SECTION 2: MEDIUM PROBLEMS ---

# 16
pending_tasks = ["email", "report", "cleaning", "meeting"]
pending_tasks.remove("cleaning")
print("Pending Tasks:", pending_tasks)

# 17
support_queue = ["Ticket_1", "Ticket_2", "Ticket_3"]
current_ticket = support_queue.pop(0)
print("Current Ticket:", current_ticket)
print("Remaining Queue:", support_queue)

# 18
data_samples = [10, 20, 999, 999, 999, 30, 40]
del data_samples[2:5]
print("Clean Data:", data_samples)

# 19
session_cache = ["token123", "user_data", "theme_pref"]
session_cache.clear()
print("Cache Length:", len(session_cache))

# 20
logs = ["INFO", "WARN"]
logs.insert(len(logs), "ERROR")
print("Logs:", logs)

# 21
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
even_indexed = numbers[0::2]
print("Even-indexed:", even_indexed)

# 22
odd_indexed = numbers[1::2]
print("Odd-indexed:", odd_indexed)

# 23
temperatures = [22.5, 31.0, 18.2, 29.4]
temperatures.sort(reverse=True)
print("Descending Temps:", temperatures)

# 24
scores = [10, 20, 30, 20, 40]
found_idx = scores.index(20, 2)
print("Index of second 20:", found_idx)

# 25
matrix = [[10, 20, 30], [40, 50, 60], [70, 80, 90]]
print("Value 60:", matrix[1][2])
print("Value 70:", matrix[2][0])

# 26
employees = [["Emp1", "Sales", 50000], ["Emp2", "IT", 60000]]
employees[1][2] = 65000
print("Updated Employees:", employees)

# 27
categories = [["Apple", "Banana"], ["Carrot", "Potato"]]
categories[1].append("Broccoli")
print("Updated Categories:", categories)

# 28
nested_data = [1, [2, [3, 4, [5]]]]
val_5 = nested_data[1][1][2][0]
print("Extracted Value:", val_5)

# 29
coordinates = (12.97, 77.59)
try:
    coordinates[0] = 13.00
except TypeError:
    print("Tuples cannot be changed!")

# 30
var1 = ("standalone")
var2 = ("standalone",)
print("var1 type:", type(var1))  # <class 'str'>
print("var2 type:", type(var2))  # <class 'tuple'>

# 31
rgb_color = (255, 128, 0, 0.8)
rgb_only = rgb_color[:3]
alpha = rgb_color[-1]
print("RGB:", rgb_only, "| Alpha:", alpha)

# 32
feedback_ratings = (5, 3, 5, 4, 5, 2, 1, 5, 4)
print("Rating 5 Count:", feedback_ratings.count(5))

# 33
tuple_a = (1, 2)
tuple_b = (3, 4)
tuple_c = tuple_a + tuple_b
tuple_a = tuple_a + tuple_b  # Creates a NEW tuple object and binds variable tuple_a to it.
print("Reassigned tuple_a:", tuple_a)

# 34
valid_codes = (101, 102, 103)
target = 105
if target in valid_codes:
    print("Index:", valid_codes.index(target))
else:
    print(f"Code {target} not present in tuple")


# --- SECTION 3: HARD PROBLEMS ---

# 35
dataset = [99, 20, 30, 40, 11]
dataset[0], dataset[-1] = dataset[-1], dataset[0]
print("Swapped:", dataset)

# 36
user_tags = ["python", "sql", "html", "css", "javascript"]
tag_to_remove = input("Enter tag to remove: ")
if tag_to_remove in user_tags:
    idx = user_tags.index(tag_to_remove)
    del user_tags[idx]
    print("Updated Tags:", user_tags)
else:
    print("Tag not found")

# 37
warehouse = [["ItemA", 150], ["ItemB", 0], ["ItemC", 45]]
if warehouse[1][1] == 0:
    warehouse[1][1] = 50
    warehouse[1].append("RESTOCKED")
print("Warehouse Status:", warehouse)

# 38
grid = [[1, 2], [3, 4], [5, 6]]
flat_grid = grid[0] + grid[1] + grid[2]
print("Flat Grid:", flat_grid)

# 39
sequence = [1, 2, 9, 9, 9, 6]
sequence[2:5] = [3, 4, 5]
print("Replaced Slice:", sequence)

# 40
record_list = [("ID01", "Active"), ("ID02", "Pending")]
record_list[1] = ("ID02", "Completed")
print("Updated Records:", record_list)

# 41
mutable_tuple = (10, 20, ["Python", "Java"])
mutable_tuple[2].append("SQL")
print("Tuple with modified list:", mutable_tuple)
# Explanation: The tuple holds a reference to the list object. Modifying the list content does not change the reference stored in the tuple.

# 42
items = ["A", "B", "C"]
print("Slice beyond bounds:", items[0:100])
# Slicing gracefully handles out-of-range indices by clamping them to len(items), whereas direct index lookup requires an exact element.

# 43
data = [10, 20, 30, 40, 50]
mid_idx = len(data) // 2
print("Middle Element:", data[mid_idx])

# 44
logs = ["START", "RUNNING", "ERROR_01", "ERROR_02", "END"]
err_idx = logs.index("ERROR_01")
logs[err_idx:err_idx+2] = ["RESOLVED"]
print("Clean Logs:", logs)

# 45
audit_trail = ["login", "view_page", "click_button"]
audit_trail.append("logout")
audit_trail.insert(1, "verify_2fa")
if "unauthorized_access" not in audit_trail:
    audit_trail.append("clean_session")
print("Audit Trail:", audit_trail)
print("Length:", len(audit_trail))

# 46
nums = [1, 2, 3, 4, 5]
rotated_left = nums[1:] + nums[:1]
print("Rotated Left:", rotated_left)

# 47
nums = [1, 2, 3, 4, 5]
rotated_right = nums[-2:] + nums[:-2]
print("Rotated Right:", rotated_right)

# 48
tickets = [["T3", 3], ["T1", 1], ["T4", 4], ["T2", 2]]
tickets.sort(key=lambda x: x[1])
print("Sorted Tickets:", tickets)

# 49
word_list = ["r", "a", "d", "a", "r"]
if word_list == word_list[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")

# 50
stack = ["v1", "v2", "v3"]
if len(stack) > 0:
    top_item = stack.pop()
    print("Popped Item:", top_item)
else:
    print("Stack is empty")

# 51
matrix_3x3 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
matrix_3x3[0], matrix_3x3[2] = matrix_3x3[2], matrix_3x3[0]
print("Swapped Matrix:", matrix_3x3)

# 52
user_record = ("Zahoor", 28, "Data Analyst", "Delhi")
name, age, role, location = user_record
print(f"{name} is a {age}-year-old {role} living in {location}.")