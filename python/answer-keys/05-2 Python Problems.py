# --- SECTION 1: SIMPLE PROBLEMS ---

# 1
empty_tuple = ()
empty_tuple2 = tuple()
print("type empty_tuple:", type(empty_tuple))
print("type empty_tuple2:", type(empty_tuple2))

# 2
val1 = ("Data Analytics")
val2 = ("Data Analytics",)
print("val1 type:", type(val1))  # <class 'str'>
print("val2 type:", type(val2))  # <class 'tuple'>

# 3
user_record = ("Zahoor", 104, 98.5, True)
print("user_record:", user_record)
print("Length:", len(user_record))

# 4
daily_temperatures = (22.5, 24.0, 19.8, 25.1, 21.3)
print("First:", daily_temperatures[0])
print("Last:", daily_temperatures[-1])

# 5
cities = ("Delhi", "Mumbai", "Srinagar", "Bangalore", "Kolkata")
print("Third City:", cities[2])

# 6
months = ("Jan", "Feb", "Mar", "Apr", "May", "Jun")
print("First 3 Months:", months[0:3])

# 7
status_codes = (200, 201, 301, 404, 500)
print("Last 2 Codes:", status_codes[-2:])

# 8
digits = (0, 1, 2, 3, 4, 5, 6, 7, 8, 9)
print("Even Index Elements:", digits[::2])

# 9
letters = ("a", "b", "c", "d")
reversed_letters = letters[::-1]
print("Reversed Letters:", reversed_letters)

# 10
quarter1 = ("Jan", "Feb", "Mar")
quarter2 = ("Apr", "May", "Jun")
first_half = quarter1 + quarter2
print("First Half:", first_half)

# 11
divider = ("-",)
banner = divider * 15
print("Banner:", banner)

# 12
roles = ("admin", "editor", "viewer")
print("Is editor present?:", "editor" in roles)

# 13
responses = ("Yes", "No", "Yes", "Yes", "No", "Maybe", "Yes")
print("'Yes' Count:", responses.count("Yes"))

# 14
product_skus = ("SKU-10", "SKU-20", "SKU-30", "SKU-40")
print("Index of SKU-30:", product_skus.index("SKU-30"))

# 15
scores = (10, 20, 30, 20, 40, 20, 50)
print("Index of 20 after index 2:", scores.index(20, 2))


# --- SECTION 2: MEDIUM PROBLEMS ---

# 16
coordinates = (12.97, 77.59)
# coordinates[0] = 13.00  # Raises TypeError: 'tuple' object does not support item assignment

# 17
original_tuple = ("Python", "SQL", "Excel")
temp_list = list(original_tuple)
temp_list.append("Power BI")
updated_tuple = tuple(temp_list)
print("Updated Tuple:", updated_tuple)

# 18
item_codes = (101, 999, 102, 103)
temp_list2 = list(item_codes)
temp_list2.remove(999)
clean_codes = tuple(temp_list2)
print("Clean Codes:", clean_codes)

# 19
config = ("v1.0", "active")
config = config + ("dark_theme",)  # Re-assignment binds 'config' to a brand new tuple object
print("Reassigned Config:", config)

# 20
point = (10, 20)
x, y = point
print("x:", x, "| y:", y)

# 21
person = ("Padder", 29, "Data Analyst")
name, age, profession = person
print(f"{name} is {age} years old and works as a {profession}.")

# 22
a = 5
b = 10
a, b = b, a
print("a:", a, "| b:", b)

# 23
scores = (95, 88, 72, 64, 90)
highest, *middle_scores, latest = scores
print("Highest:", highest)
print("Middle Scores:", middle_scores)
print("Latest:", latest)

# 24
nested_tuple = ((1, 2, 3), (4, 5, 6), (7, 8, 9))
print("Value 5:", nested_tuple[1][1])
print("Value 9:", nested_tuple[2][2])

# 25
student_data = ("S101", "Aman", ("Math", 85, "Pass"))
print("Subject:", student_data[2][0])
print("Mark:", student_data[2][1])

# 26
mixed_tuple = (10, 20, ["Python", "SQL"])
mixed_tuple[2].append("Git")
print("Modified Tuple with List:", mixed_tuple)
# Permitted because the list identity/reference stored in the tuple remains unchanged.

# 27
dataset = (("a", "b"), ("c", "d", "e"), ("f",))
print("Outer Length:", len(dataset))
print("Second Inner Length:", len(dataset[1]))

# 28
salaries = (3000, 4200, 3800, 5000)
total_sal = sum(salaries)
avg_sal = total_sal / len(salaries)
print(f"Total: {total_sal}, Average: {avg_sal}")

# 29
metrics = (44.2, 12.8, 99.1, 33.5, 8.4)
print("Min:", min(metrics), "| Max:", max(metrics))

# 30
unsorted_tuple = (42, 10, 88, 3, 25)
sorted_tuple = tuple(sorted(unsorted_tuple))
print("Sorted Tuple:", sorted_tuple)


# --- SECTION 3: HARD PROBLEMS ---

# 31
small_tuple = (1, 2, 3)
print("Slice Beyond Length:", small_tuple[0:100])

# 32
database_ids = (1001, 1002, 1004, 1005)
if 1003 in database_ids:
    print("Index:", database_ids.index(1003))
else:
    print("ID 1003 not found in database")

# 33
date_str = "2026-10-15"
date_tuple = (date_str[:4], date_str[5:7], date_str[8:])
print("Date Tuple:", date_tuple)

# 34
matrix = ((10, 20, 30), (40, 50, 60), (70, 80, 90))
row2 = matrix[1]
mid_elem = row2[1]
print("Row 2:", row2, "| Middle Elem:", mid_elem)

# 35
raw_logs = ("START", "RUNNING", "ERROR", "END")
clean_logs = raw_logs[:2] + ("SUCCESS",) + raw_logs[3:]
print("Clean Logs:", clean_logs)

# 36
tuple1 = (1, 2, 5)
tuple2 = (1, 2, 3)
print("Is tuple1 > tuple2?:", tuple1 > tuple2)  # True (5 > 3)

# 37
user_input = ("Zahoor", "Delhi", "India")
if len(user_input) == 3:
    print("Valid 3-Field Address")
else:
    print("Invalid Field Count")

# 38
address_tuple = ("Srinagar", "JK", "190001")
city, state, zip_code = address_tuple
location_string = city + ", " + state + " - " + zip_code
print("Location String:", location_string)

# 39
pair_tuple = ((1, 2), (3, 4), (5, 6))
flat_tuple = pair_tuple[0] + pair_tuple[1] + pair_tuple[2]
print("Flat Tuple:", flat_tuple)

# 40
grid_map = {(0, 0): "Start", (0, 1): "Path", (1, 1): "Goal"}
print("Goal Location:", grid_map[(1, 1)])
# Tuples are immutable and hashable, making them valid dictionary keys, whereas lists are mutable and unhashable.

# 41
data_tuple = (5, 10)
padded_tuple = data_tuple + (0,) * 3
print("Padded Tuple:", padded_tuple)

# 42
values = (100, 200, 300, 400, 500)
mid = len(values) // 2
print("Middle Element:", values[mid])

# 43
sequence = (10, 20, 30, 40, 10)
if sequence[0] == sequence[-1]:
    print("Circular Sequence")
else:
    print("Linear Sequence")

# 44
duplicate_data = (1, 2, 2, 3, 4, 4, 4, 5)
unique_count = len(set(duplicate_data))
print("Unique Items Count:", unique_count)

# 45
students = (("Aman", 85), ("Riya", 92), ("Zahoor", 78))
if students[1][1] >= 90:
    print("Riya qualifies for scholarship")

# 46
letters = ("a", "b", "c", "d", "e", "f")
idx = letters.index("c")
print("Element 2 steps ahead:", letters[idx + 2])

# 47
numbers = (1, 2, 3, 4, 5)
swapped = (numbers[-1],) + numbers[1:-1] + (numbers[0],)
print("Swapped Tuple:", swapped)

# 48
sensor_data = (101, "25.4", True)
if type(sensor_data[1]) == str:
    print("Needs Type Casting")

# 49
alphabet = ("a", "b", "c", "d", "e", "f", "g", "h")
print("Every 3rd Element:", alphabet[::3])

# 50
tup1 = (1, 2)
tup2 = (3, 4)
combined = (*tup1, *tup2)
print("Combined Tuple:", combined)

# 51
items = ("apple", "banana", "apple", "cherry", "apple")
idx1 = items.index("apple")
idx2 = items.index("apple", idx1 + 1)
print("Second 'apple' index:", idx2)

# 52
sample = (10, 20, 30, 40)
if type(sample[0]) == type(sample[1]) == type(sample[2]) == type(sample[3]) == int:
    print("All Integer Fields")