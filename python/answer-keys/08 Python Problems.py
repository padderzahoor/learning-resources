# --- SECTION 1: SIMPLE PROBLEMS ---

# 1
def say_hello():
    print("Welcome to Data Analytics Training!")
say_hello()

# 2
# Built-in functions are pre-defined by Python (e.g., len(), print()). User-defined functions are created by developers using the 'def' keyword.

# 3
def greet_user(name):
    print(f"Hello, {name}! Let's analyze some data.")
greet_user("Zahoor")

# 4
def calculate_area(length, width):
    print(length * width)
calculate_area(10, 5)

# 5
calculate_area(width=8, length=12)

# 6
def apply_tax(subtotal, tax_rate=0.05):
    print(subtotal + (subtotal * tax_rate))
apply_tax(200.0)
apply_tax(500.0, 0.08)

# 7
def setup_connection(host="localhost", port=5432, timeout=30):
    print(f"Connecting to {host}:{port} with timeout {timeout}s")
setup_connection()
setup_connection(port=3306, timeout=10)

# 8
def add_numbers_print(a, b):
    print(a + b)

def add_numbers_return(a, b):
    return a + b

res1 = add_numbers_print(3, 4)  # prints 7, returns None
res2 = add_numbers_return(3, 4) # returns 7
print(type(res1), type(res2))   # <class 'NoneType'> <class 'int'>

# 9
def square_number(num):
    return num ** 2
result = square_number(9)
print(result)

# 10
def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32
print(celsius_to_fahrenheit(25.0))

# 11
def is_even(number):
    return number % 2 == 0
print(is_even(14), is_even(17))

# 12
def format_full_name(first, last):
    return f"{last.capitalize()}, {first.capitalize()}"
print(format_full_name("zahoor", "padder"))

# 13
def calculate_total(*args):
    total = 0
    for num in args:
        total += num
    return total
print(calculate_total(10, 20, 30, 40))

# 14
def find_maximum(*args):
    max_val = args[0]
    for num in args:
        if num > max_val:
            max_val = num
    return max_val
print(find_maximum(15, 88, 42, 99, 11))

# 15
def print_user_profile(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")
print_user_profile(name="Sarah", role="Analyst", city="Delhi")

# 16
def create_config(**kwargs):
    return kwargs
print(create_config(host="127.0.0.1", ssl=True))

# 17
def log_event(level, *messages):
    print(f"[{level.upper()}]")
    for msg in messages:
        print(f" - {msg}")
log_event("warn", "High memory usage", "Check disk space")

# 18
def complex_processor(mode, *args, active=True, **kwargs):
    print(f"Mode: {mode}, Active: {active}")
    print(f"Args: {args}")
    print(f"Kwargs: {kwargs}")
complex_processor("fast", 1, 2, 3, active=False, timeout=60)


# --- SECTION 2: MEDIUM PROBLEMS ---

# 19
def sum_list(numbers):
    total = 0
    for n in numbers:
        total += n
    return total
print(sum_list([10, 20, 30]))

# 20
def filter_positive(numbers):
    positives = []
    for n in numbers:
        if n > 0:
            positives.append(n)
    return positives
print(filter_positive([-5, 3, 0, 12, -1, 8]))

# 21
def get_min_max(data_tuple):
    return (min(data_tuple), max(data_tuple))
print(get_min_max((45, 12, 89, 33, 67)))

# 22
def remove_duplicates(input_list):
    clean = []
    for item in input_list:
        if item not in clean:
            clean.append(item)
    return clean
print(remove_duplicates([1, 2, 2, 3, 1, 4]))

# 23
def clean_strings(string_list):
    cleaned = []
    for s in string_list:
        cleaned.append(s.strip().lower())
    return cleaned
print(clean_strings(["  Python ", " SQL ", "Excel"]))

# 24
def calculate_cart_total(cart_dict):
    total = 0.0
    for price in cart_dict.values():
        total += price
    return total
print(calculate_cart_total({"item1": 20.0, "item2": 15.5}))

# 25
def check_permission(permissions_dict, target_key):
    return target_key in permissions_dict
print(check_permission({"read": True}, "read"))

# 26
def invert_mapping(mapping_dict):
    inverted = {}
    for k, v in mapping_dict.items():
        inverted[v] = k
    return inverted
print(invert_mapping({"a": 1, "b": 2}))

# 27
def find_common_skills(set_a, set_b):
    return set_a & set_b
print(find_common_skills({"SQL", "Python"}, {"Python", "Java"}))

# 28
def count_words(sentence):
    words = sentence.lower().split()
    counts = {}
    for w in words:
        counts[w] = counts.get(w, 0) + 1
    return counts
print(count_words("data analysis and data science"))

# 29
def compute_factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact
print(compute_factorial(5))

# 30
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True
print(is_prime(29), is_prime(4))

# 31
def generate_fibonacci(limit):
    if limit <= 0:
        return []
    if limit == 1:
        return [0]
    fib = [0, 1]
    for _ in range(limit - 2):
        fib.append(fib[-1] + fib[-2])
    return fib
print(generate_fibonacci(8))

# 32
def search_item(collection, target):
    for idx, val in enumerate(collection):
        if val == target:
            return idx
    return -1
print(search_item(["apple", "banana", "cherry"], "banana"))

# 33
def calculate_moving_average(data_list, window_size):
    averages = []
    for i in range(len(data_list) - window_size + 1):
        window = data_list[i:i + window_size]
        averages.append(sum(window) / window_size)
    return averages
print(calculate_moving_average([10, 20, 30, 40, 50], 3))

# 34
def flatten_2d_list(matrix):
    flat = []
    for row in matrix:
        for val in row:
            flat.append(val)
    return flat
print(flatten_2d_list([[1, 2], [3, 4]]))

# 35
def summarize_transactions(transactions_list):
    balance = 0.0
    for tx_type, amount in transactions_list:
        if tx_type == "DEP":
            balance += amount
        elif tx_type == "WITH":
            balance -= amount
    return balance
print(summarize_transactions([("DEP", 500), ("WITH", 120), ("DEP", 200)]))


# --- SECTION 3: HARD PROBLEMS ---

# 36
def analyze_sales(sales_records):
    total_revenue = 0.0
    total_items = 0
    highest_price = 0.0
    for record in sales_records:
        rev = record["price"] * record["qty"]
        total_revenue += rev
        total_items += record["qty"]
        if record["price"] > highest_price:
            highest_price = record["price"]
    return {
        "total_revenue": total_revenue,
        "total_items_sold": total_items,
        "highest_priced_item": highest_price
    }
print(analyze_sales([{"item": "Laptop", "price": 1000, "qty": 2}, {"item": "Mouse", "price": 25, "qty": 10}]))

# 37
def build_sql_query(table_name, *columns, **filters):
    cols = ", ".join(columns) if columns else "*"
    query = f"SELECT {cols} FROM {table_name}"
    if filters:
        conditions = []
        for k, v in filters.items():
            conditions.append(f"{k} = '{v}'" if isinstance(v, str) else f"{k} = {v}")
        query += " WHERE " + " AND ".join(conditions)
    return query + ";"
print(build_sql_query("users", "id", "name", status="active", role="admin"))

# 38
def merge_configurations(default_config, *override_configs, **custom_settings):
    merged = default_config.copy()
    for cfg in override_configs:
        merged.update(cfg)
    merged.update(custom_settings)
    return merged
print(merge_configurations({"host": "localhost", "port": 80}, {"port": 8080}, timeout=45))

# 39
def generate_report_card(student_name, *exam_scores, **metadata):
    avg = sum(exam_scores) / len(exam_scores) if exam_scores else 0
    if avg >= 90: grade = "A"
    elif avg >= 75: grade = "B"
    elif avg >= 60: grade = "C"
    else: grade = "F"
    report = {"student": student_name, "average": avg, "grade": grade}
    report.update(metadata)
    return report
print(generate_report_card("Aman", 88, 92, 95, semester="Fall 2026"))

# 40
def clean_dataset(dataset_list, remove_nulls=True, uppercase_strings=True):
    cleaned = []
    for item in dataset_list:
        if remove_nulls and (item is None or item == ""):
            continue
        if isinstance(item, str):
            item = item.strip()
            if uppercase_strings:
                item = item.upper()
        cleaned.append(item)
    return cleaned
print(clean_dataset([" apple ", "", None, "banana"]))

# 41
def transpose_matrix(matrix):
    if not matrix: return []
    rows = len(matrix)
    cols = len(matrix[0])
    transposed = []
    for j in range(cols):
        new_row = []
        for i in range(rows):
            new_row.append(matrix[i][j])
        transposed.append(new_row)
    return transposed
print(transpose_matrix([[1, 2], [3, 4], [5, 6]]))

# 42
def group_by_category(items_list):
    grouped = {}
    for item in items_list:
        cat = item["category"]
        price = item["price"]
        if cat not in grouped:
            grouped[cat] = []
        grouped[cat].append(price)
    return grouped
print(group_by_category([{"category": "Tech", "price": 1000}, {"category": "Apparel", "price": 40}, {"category": "Tech", "price": 500}]))

# 43
def authorize_user(username, password, session_db, required_role="Viewer"):
    user_record = session_db.get(username)
    if not user_record:
        return False
    return user_record.get("password") == password and user_record.get("role") == required_role
db = {"admin_user": {"password": "secret", "role": "Admin"}}
print(authorize_user("admin_user", "secret", db, "Admin"))

# 44
def compute_running_totals(numbers_list):
    running = []
    current_sum = 0
    for n in numbers_list:
        current_sum += n
        running.append(current_sum)
    return running
print(compute_running_totals([10, 20, 30, 40]))

# 45
def calculate_frequency_distribution(data_collection):
    total = len(data_collection)
    if total == 0: return {}
    counts = {}
    for item in data_collection:
        counts[item] = counts.get(item, 0) + 1
    shares = {}
    for item, count in counts.items():
        shares[item] = (count / total) * 100
    return shares
print(calculate_frequency_distribution(["A", "B", "A", "C", "B", "A"]))

# 46
def deep_search(nested_dict, target_key):
    if target_key in nested_dict:
        return nested_dict[target_key]
    for k, v in nested_dict.items():
        if isinstance(v, dict):
            res = deep_search(v, target_key)
            if res != "Not Found":
                return res
    return "Not Found"
nested = {"level1": {"level2": {"target": 42}}}
print(deep_search(nested, "target"))

# 47
def sort_employees_by_salary(employee_list):
    return sorted(employee_list, key=lambda x: x["salary"], reverse=True)
print(sort_employees_by_salary([{"name": "Alice", "salary": 50000}, {"name": "Bob", "salary": 75000}]))

# 48
def paginate_records(records_list, page_number=1, page_size=10):
    start = (page_number - 1) * page_size
    end = start + page_size
    return records_list[start:end]
print(paginate_records(list(range(1, 26)), page_number=2, page_size=5))

# 49
def detect_outliers(numeric_list, threshold=2.0):
    if not numeric_list: return []
    mean_val = sum(numeric_list) / len(numeric_list)
    # Simplified approximate deviation check
    outliers = []
    for n in numeric_list:
        if abs(n - mean_val) > (threshold * 10): # illustrative check
            outliers.append(n)
    return outliers

# 50
def parse_server_logs(logs_list, severity_filter="ERROR"):
    matched = []
    for log in logs_list:
        if severity_filter in log:
            matched.append(log)
    return matched
print(parse_server_logs(["[INFO] OK", "[ERROR] DB Timeout", "[WARN] Low Disk"], "ERROR"))

# 51
def project_investment(principal, annual_rate, years):
    balances = []
    current = principal
    for _ in range(years):
        current += current * annual_rate
        balances.append(current)
    return balances
print(project_investment(1000.0, 0.05, 3))

# 52
def run_data_pipeline(raw_data, transform_func, filter_func):
    transformed = [transform_func(item) for item in raw_data]
    filtered = [item for item in transformed if filter_func(item)]
    return filtered
print(run_data_pipeline([" apple ", "", "banana"], lambda x: x.strip().upper(), lambda x: len(x) > 0))