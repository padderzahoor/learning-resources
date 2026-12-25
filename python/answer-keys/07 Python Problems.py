# --- SECTION 1: SIMPLE PROBLEMS ---

# 1
for i in range(1, 11):
    print(i)

# 2
for i in range(2, 21, 2):
    print(i)

# 3
for i in range(10, 0, -1):
    print(i)
print("Blastoff!")

# 4
total_sum = 0
for i in range(1, 101):
    total_sum += i
print("Total Sum 1-100:", total_sum)

# 5
counter = 1
while counter <= 5:
    print(counter)
    counter += 1

# 6
cities = ["Delhi", "Mumbai", "Srinagar", "Bangalore"]
for city in cities:
    print(city)

# 7
word = "Python"
for char in word:
    print(char)

# 8
prices = (12.50, 45.00, 9.99, 100.00)
total_sum = 0.0
for price in prices:
    total_sum += price
print("Total Sum:", total_sum)

# 9
unique_tags = {"data", "sql", "python", "analytics"}
for tag in unique_tags:
    print(tag)

# 10
employee = {"name": "Zahoor", "role": "Analyst", "salary": 65000}
for k in employee.keys():
    print(k)

# 11
for key, value in employee.items():
    print(f"{key}: {value}")

# 12
numbers = [10, 20, 30, 999, 40, 50]
for num in numbers:
    if num == 999:
        break
    print(num)

# 13
for i in range(1, 11):
    if i % 2 != 0:
        continue
    print(i)

# 14
items = ["item1", "item2", "item3"]
for item in items:
    if item == "item2":
        pass
    else:
        print(item)

# 15
val = 10
while True:
    val -= 1
    if val == 0:
        break
print("Loop exited safely, val is 0")


# --- SECTION 2: MEDIUM PROBLEMS ---

# 16
raw_numbers = [12, 7, 23, 42, 18, 29, 30]
evens = []
odds = []
for n in raw_numbers:
    if n % 2 == 0:
        evens.append(n)
    else:
        odds.append(n)
print("Evens:", evens, "| Odds:", odds)

# 17
text = "Data Science"
vowels = "aeiou"
vowel_count = 0
for char in text.lower():
    if char in vowels:
        vowel_count += 1
print("Vowel Count:", vowel_count)

# 18
scores = [78, 92, 45, 88, 99, 63]
highest = scores[0]
for score in scores:
    if score > highest:
        highest = score
print("Highest Score:", highest)

# 19
n = 6
factorial = 1
for i in range(1, n + 1):
    factorial *= i
print(f"Factorial of {n}:", factorial)

# 20
dirty_strings = ["  sales ", "PRODUCT ", "  inventory  "]
clean_strings = []
for item in dirty_strings:
    clean_strings.append(item.strip().lower())
print("Clean Strings:", clean_strings)

# 21
tasks = ["email", "analysis", "reporting", "review"]
for idx, task in enumerate(tasks, start=1):
    print(f"{idx}. {task}")

# 22
products = ["Laptop", "Mouse", "Keyboard"]
prices = [800, 25, 45]
for prod, price in zip(products, prices):
    print(f"{prod} costs ${price}")

# 23
logs = ["INFO: Start", "ERROR: Db failed", "WARN: Low Memory", "ERROR: Auth timeout"]
error_indices = []
for idx, log in enumerate(logs):
    if "ERROR" in log:
        error_indices.append(idx)
print("Error Indices:", error_indices)

# 24
letters = ["a", "b", "c", "d", "e"]
for i in range(len(letters) - 1, -1, -1):
    print(letters[i])

# 25
stock_levels = {"laptops": 12, "desktops": 0, "monitors": 5, "keyboards": 0}
out_of_stock = []
for item, qty in stock_levels.items():
    if qty == 0:
        out_of_stock.append(item)
print("Out of stock items:", out_of_stock)

# 26
for i in range(1, 6):
    for j in range(1, 6):
        print(f"{i*j:2d}", end=" ")
    print()

# 27
n = 5
for i in range(1, n + 1):
    print("*" * i)

# 28
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened = []
for row in matrix:
    for val in row:
        flattened.append(val)
print("Flattened List:", flattened)

# 29
quarterly_sales = [[1000, 1500], [2000, 2200], [1800, 1900]]
for idx, qtr in enumerate(quarterly_sales, start=1):
    qtr_total = 0
    for val in qtr:
        qtr_total += val
    print(f"Quarter {idx} Total: {qtr_total}")

# 30
numbers = [2, 4, 6, 8, 10]
for num in numbers:
    if num % 2 != 0:
        print("Odd number found:", num)
        break
else:
    print("All numbers are even")


# --- SECTION 3: HARD PROBLEMS ---

# 31
fib_sequence = [0, 1]
for i in range(2, 15):
    next_val = fib_sequence[-1] + fib_sequence[-2]
    fib_sequence.append(next_val)
print("Fibonacci First 15:", fib_sequence)

# 32
num = 29
for i in range(2, num):
    if num % i == 0:
        print(f"{num} is not prime")
        break
else:
    print(f"{num} is prime")

# 33
primes = []
for possible_prime in range(2, 51):
    is_prime = True
    for divisor in range(2, possible_prime):
        if possible_prime % divisor == 0:
            is_prime = False
            break
    if is_prime:
        primes.append(possible_prime)
print("Primes 2-50:", primes)

# 34
sales_data = {
    "Store_A": {"laptops": 15, "phones": 30, "monitors": 10},
    "Store_B": {"laptops": 20, "phones": 12, "monitors": 25},
    "Store_C": {"laptops": 8, "phones": 45, "monitors": 18}
}
total_laptops = 0
for store, inventory in sales_data.items():
    for item, qty in inventory.items():
        if item == "laptops":
            total_laptops += qty
print("Total Laptops Sold:", total_laptops)

# 35
activity_logs = ["active", "active", "warning", "active", "inactive", "active"]
active_count = 0
churn_count = 0
for status in activity_logs:
    if status == "active":
        active_count += 1
    elif status == "inactive":
        churn_count += 1
        if churn_count == 2:
            print("Stopped processing due to reaching churn threshold")
            break
print("Active Count:", active_count, "| Churn Count:", churn_count)

# 36
duplicate_list = ["apple", "banana", "apple", "cherry", "banana", "date"]
unique_list = []
for item in duplicate_list:
    if item not in unique_list:
        unique_list.append(item)
print("Unique Ordered List:", unique_list)

# 37
correct_pin = "5432"
attempts = 0
max_attempts = 3
mock_inputs = ["1111", "2222", "5432"]
while attempts < max_attempts:
    user_input = mock_inputs[attempts]
    if user_input == correct_pin:
        print("Access Granted")
        break
    attempts += 1
else:
    print("Account Locked")

# 38
warehouse_stock = 150
orders = [30, 45, 50, 40, 20]
for order in orders:
    if order > warehouse_stock:
        print(f"Order of {order} units cannot be fulfilled (Only {warehouse_stock} left)")
        continue
    warehouse_stock -= order
    print(f"Fulfilled {order} units. Remaining: {warehouse_stock}")

# 39
original_matrix = [[1, 2], [3, 4], [5, 6]]
transposed_matrix = []
num_rows = len(original_matrix)
num_cols = len(original_matrix[0])
for j in range(num_cols):
    new_row = []
    for i in range(num_rows):
        new_row.append(original_matrix[i][j])
    transposed_matrix.append(new_row)
print("Transposed Matrix:", transposed_matrix)

# 40
amounts = [10, 25, 30, 45, 50]
target_sum = 75
matching_pairs = []
for i in range(len(amounts)):
    for j in range(i + 1, len(amounts)):
        if amounts[i] + amounts[j] == target_sum:
            matching_pairs.append((amounts[i], amounts[j]))
print("Matching Pairs:", matching_pairs)

# 41
data_stream = "AAABBBCCDAAA"
compressed = ""
if len(data_stream) > 0:
    count = 1
    for i in range(1, len(data_stream)):
        if data_stream[i] == data_stream[i - 1]:
            count += 1
        else:
            compressed += str(count) + data_stream[i - 1]
            count = 1
    compressed += str(count) + data_stream[-1]
print("Compressed Data Stream:", compressed)

# 42
inventory = [
    {"name": "Laptop", "cat": "Tech", "price": 1000},
    {"name": "Shirt", "cat": "Apparel", "price": 40},
    {"name": "Phone", "cat": "Tech", "price": 500},
    {"name": "Jeans", "cat": "Apparel", "price": 60}
]
category_totals = {}
for item in inventory:
    cat = item["cat"]
    price = item["price"]
    if cat not in category_totals:
        category_totals[cat] = 0
    category_totals[cat] += price
print("Category Totals:", category_totals)

# 43
records = list(range(1, 28))
batch_size = 5
for i in range(0, len(records), batch_size):
    batch = records[i:i + batch_size]
    print("Processing Batch:", batch)

# 44
sentence = "data science is awesome and data analysis is fun"
words = sentence.lower().split()
word_counts = {}
for word in words:
    if word not in word_counts:
        word_counts[word] = 0
    word_counts[word] += 1
print("Word Frequencies:", word_counts)

# 45
for r in range(5):
    for c in range(5):
        print(f"({r},{c})", end=" ")
    print()

# 46
numbers = [45, 12, 89, 33, 67]
for i in range(len(numbers) - 1):
    if numbers[i] > numbers[i + 1]:
        numbers[i], numbers[i + 1] = numbers[i + 1], numbers[i]
print("List after 1 Bubble Pass:", numbers)

# 47
data = [10, 20, 30, 40, 50, 60]
window_size = 3
moving_averages = []
for i in range(len(data) - window_size + 1):
    window = data[i:i + window_size]
    avg = sum(window) / window_size
    moving_averages.append(avg)
print("3-Period Moving Averages:", moving_averages)

# 48
nested_records = [[12, 15], [], [18, 22, 25], [], [30]]
filtered_flat = []
for sublist in nested_records:
    for val in sublist:
        if val > 15:
            filtered_flat.append(val)
print("Filtered Flat List:", filtered_flat)

# 49
user_roles = {"Alice": "Admin", "Bob": "Viewer", "Charlie": "Admin", "David": "Editor"}
role_to_users = {}
for user, role in user_roles.items():
    if role not in role_to_users:
        role_to_users[role] = []
    role_to_users[role].append(user)
print("Inverted Role Dict:", role_to_users)

# 50
db_users = [101, 102, 103, 104, 105]
active_session_users = [102, 105, 108]
inactive_users = []
for user_id in db_users:
    if user_id not in active_session_users:
        inactive_users.append(user_id)
print("Inactive Users:", inactive_users)

# 51
pairs = [(100, 2), (50, 0), (80, 4), (0, 10), (60, 0)]
results = []
for dividend, divisor in pairs:
    if divisor == 0:
        print(f"Warning: Division by zero skipped for pair ({dividend}, {divisor})")
        continue
    results.append(dividend / divisor)
print("Safe Division Results:", results)

# 52
account_balance = 1000.0
ledger = [("DEP", 200), ("WITH", 150), ("WITH", 1200), ("DEP", 500), ("WITH", 100)]
for tx_type, amount in ledger:
    if tx_type == "DEP":
        account_balance += amount
    elif tx_type == "WITH":
        if account_balance >= amount:
            account_balance -= amount
        else:
            print(f"Overdraft prevented for amount: {amount}")
print("Final Consolidated Balance:", account_balance)