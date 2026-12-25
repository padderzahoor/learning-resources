# --- SECTION 1: SIMPLE PROBLEMS ---

# 1
user_profile = {}
sys_config = dict()
print("user_profile type:", type(user_profile))
print("sys_config type:", type(sys_config))

# 2
employee = {
    "id": 101,
    "name": "Sarah",
    "skills": ["Python", "SQL"],
    "is_active": True
}
print("Employee:", employee)

# 3
data_list = ["Apple", "Banana"]
data_dict = {"fruit1": "Apple", "fruit2": "Banana"}
print("List by index:", data_list[1])
print("Dict by key:", data_dict["fruit2"])

# 4
product = {"title": "Wireless Mouse", "price": 29.99}
product["price"] = 24.99
print("Updated Product:", product)

# 5
student = {"name": "Aman", "grade": "A"}
student["age"] = 21
print("Updated Student:", student)

# 6
inventory = {"apples": 50, "bananas": 30}
try:
    val = inventory["oranges"]
except KeyError:
    print("Key not found")

# 7
print("Get missing key default None:", inventory.get("oranges"))

# 8
print("Get missing key custom fallback:", inventory.get("grapes", 0))

# 9
settings = {"theme": "dark"}
settings.setdefault("language", "English")
settings.setdefault("theme", "light")  # Will NOT update existing 'theme'
print("Settings:", settings)

# 10
country_codes = {"IN": "+91", "US": "+1", "UK": "+44"}
print("Total pairs:", len(country_codes))

# 11
session = {"user": "Padder", "role": "Admin", "ip": "192.168.1.1"}
ip_address = session.pop("ip")
print("Popped IP:", ip_address)
print("Updated Session:", session)

# 12
user = {"name": "Zahoor"}
email = user.pop("email", "N/A")
print("Popped Email:", email)

# 13
order = {"item": "Laptop", "qty": 1, "status": "Pending"}
removed_pair = order.popitem()
print("Removed Pair:", removed_pair)
print("Updated Order:", order)

# 14
metrics = {"accuracy": 0.95, "loss": 0.05, "epochs": 10}
print("Keys View:", metrics.keys())

# 15
print("Values View:", metrics.values())


# --- SECTION 2: MEDIUM PROBLEMS ---

# 16
base_config = {"host": "localhost", "port": 8000}
override_config = {"port": 8080, "debug": True}
base_config.update(override_config)
print("Merged Config:", base_config)

# 17
user_ids = ["usr1", "usr2", "usr3"]
user_status = dict.fromkeys(user_ids, "Inactive")
print("User Statuses:", user_status)

# 18
fields = ["first_name", "last_name", "email"]
empty_fields = dict.fromkeys(fields)
print("Empty Fields:", empty_fields)

# 19
original = {"a": 1, "b": 2}
copied_dict = original.copy()
copied_dict["a"] = 99
print("Original:", original)
print("Copied:", copied_dict)

# 20
cache = {"temp_id": 999, "data": "payload", "version": 1.0}
del cache["temp_id"]
print("Cache after del:", cache)

# 21
permissions = {"read": True, "write": False}
perm_input = input("Enter permission to check: ") if False else "read"
print("Permission exists:", perm_input in permissions)

# 22
scores = {"math": 90, "science": 85}
print("90 in keys?:", 90 in scores)             # False
print("90 in values?:", 90 in scores.values())  # True

# 23
item_prices = {"apple": 1.2, "banana": 0.5}
items_list = list(item_prices.items())
print("Items list of tuples:", items_list)

# 24
temp_data = {"session_id": 404, "token": "abc"}
temp_data.clear()
print("Cleared Dict Length:", len(temp_data))

# 25
company = {
    "dept_1": {"name": "Engineering", "team_size": 12},
    "dept_2": {"name": "Marketing", "team_size": 5}
}
print("Dept 1 Name:", company["dept_1"]["name"])
print("Dept 2 Size:", company["dept_2"]["team_size"])

# 26
company["dept_1"]["team_size"] = 15
print("Updated Dept 1 Size:", company["dept_1"]["team_size"])

# 27
company["dept_2"]["budget"] = 50000
print("Dept 2 with Budget:", company["dept_2"])

# 28
database = {
    "production": {
        "servers": {
            "primary": {"ip": "10.0.0.1", "status": "active"}
        }
    }
}
primary_ip = database["production"]["servers"]["primary"]["ip"]
print("Primary IP:", primary_ip)

# 29
secondary_ip = database.get("production", {}).get("servers", {}).get("secondary", {}).get("ip", "IP Not Assigned")
print("Secondary IP Safe Access:", secondary_ip)

# 30
app_state = {"user": {"name": "Ali", "temp_token": "xyz123"}}
del app_state["user"]["temp_token"]
print("App State after inner del:", app_state)


# --- SECTION 3: HARD PROBLEMS ---

# 31
students = {"S01": {"name": "Aman", "marks": {"math": 80, "eng": 75}}}
students["S01"]["marks"]["sci"] = 90
students["S02"] = {"name": "Riya", "marks": {}}
print("Students Database:", students)

# 32
user_data = {"fname": "Zahoor", "lname": "Padder"}
user_data["first_name"] = user_data.pop("fname")
print("Renamed Key Dict:", user_data)

# 33
payload = {"status": 200, "data": "Success"}
status = payload.get("status", "Unknown")
data = payload.get("data", "Unknown")
error = payload.get("error", "Unknown")
print(f"Status: {status}, Data: {data}, Error: {error}")

# 34
course = {"title": "Python Basics", "modules": ["Variables", "Operators", "Data Types"]}
course["modules"].append("Dictionaries")
print("Updated Course:", course)

# 35
default_settings = {"theme": "light", "notifications": True, "volume": 50}
user_preferences = {"theme": "dark", "volume": 80}
final_settings = default_settings.copy()
final_settings.update(user_preferences)
print("Default Settings:", default_settings)
print("Final Settings:", final_settings)

# 36
request_headers = {"Content-Type": "application/json", "Authorization": "Bearer token123"}
if "Authorization" in request_headers and "Accept" in request_headers:
    print("Valid Header")
else:
    print("Missing Headers")

# 37
raw_pairs = [("cat", 1), ("dog", 2), ("bird", 3)]
pet_counts = dict(raw_pairs)
print("Pet Counts Dict:", pet_counts)

# 38
page_views = {}
# Hit 1
page_views.setdefault("home_page", 0)
page_views["home_page"] += 1
# Hit 2
page_views.setdefault("home_page", 0)
page_views["home_page"] += 1
print("Page Views:", page_views)

# 39
account_balances = {"user_a": 500, "user_b": 1200}
account_balances["user_a"], account_balances["user_b"] = account_balances["user_b"], account_balances["user_a"]
print("Swapped Balances:", account_balances)

# 40
schema_v1 = {"id": int, "name": str, "email": str}
schema_v2 = {"id": int, "name": str, "email": str, "phone": str}
new_keys = schema_v2.keys() - schema_v1.keys()
print("Newly added key:", new_keys)

# 41
config = {"db": {"port": 5432}}
shallow_config = config.copy()
shallow_config["db"]["port"] = 3306
print("Original config modified due to shallow copy reference:", config)

# 42
cart = {
    "item1": {"name": "Book", "price": 15, "qty": 2},
    "item2": {"name": "Pen", "price": 2, "qty": 5}
}
item1_total = cart["item1"]["price"] * cart["item1"]["qty"]
item2_total = cart["item2"]["price"] * cart["item2"]["qty"]
total_cart_value = item1_total + item2_total
print("Total Cart Value:", total_cart_value)


# --- SECTION 4: SPECIAL SECTION ON LOOPS ---

# 43
scores = {"Alice": 85, "Bob": 92, "Charlie": 78}
for student in scores:
    print("Student Name:", student)

# 44
for student in scores:
    print(f"Student: {student}, Score: {scores[student]}")

# 45
prices = {"apple": 1.5, "banana": 0.8, "cherry": 2.5}
total_cost = 0
for price in prices.values():
    total_cost += price
print("Total Cost:", total_cost)

# 46
max_price = 0
for price in prices.values():
    if price > max_price:
        max_price = price
print("Max Price found via loop:", max_price)

# 47
stock = {"Laptop": 10, "Desktop": 5, "Tablet": 0}
for item, qty in stock.items():
    print(f"{item}: {qty} units in stock")

# 48
for item, qty in stock.items():
    if qty == 0:
        print(f"Out of stock item: {item}")

# 49
students = {
    "Aman": {"Math": 90, "Eng": 85},
    "Riya": {"Math": 95, "Eng": 92}
}
for name, report_card in students.items():
    print(f"{name}'s Math Score: {report_card['Math']}")

# 50
prices_usd = {"laptop": 1000, "phone": 500, "mouse": 25}
usd_to_inr = 83.0
prices_inr = {}
for item, price in prices_usd.items():
    prices_inr[item] = price * usd_to_inr
print("Prices in INR:", prices_inr)