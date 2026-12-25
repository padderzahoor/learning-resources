# --- SECTION 1: SIMPLE PROBLEMS ---

# 1
active_users = set()
user_data = {}
print("type active_users:", type(active_users))  # <class 'set'>
print("type user_data:", type(user_data))        # <class 'dict'>

# 2
visitor_ids = {101, 102, 101, 103, 102}
print("Deduplicated Set:", visitor_ids)          # {101, 102, 103}

# 3
roles = {"admin", "editor"}
roles.add("viewer")
print("Roles:", roles)

# 4
existing_tags = {"python", "data"}
existing_tags.update(["sql", "excel", "power_bi"])
print("Updated Tags:", existing_tags)

# 5
allowed_ips = {"192.168.1.1", "10.0.0.1", "172.16.0.1"}
print("Is 10.0.0.1 allowed?:", "10.0.0.1" in allowed_ips)
print("Total IPs:", len(allowed_ips))

# 6
skills = {"Python", "SQL", "Excel"}
skills.discard("Excel")
skills.discard("Java")  # No error raised
print("Skills after safe discard:", skills)

# 7
categories = {"Electronics", "Clothing", "Books"}
categories.remove("Books")
print("Categories:", categories)

# 8
queue_ids = {501, 502, 503, 504}
removed_id = queue_ids.pop()
print("Popped ID:", removed_id)
print("Remaining Queue:", queue_ids)

# 9
cache_tokens = {"tok_1", "tok_2", "tok_3"}
cache_tokens.clear()
print("Cleared Tokens:", cache_tokens)
print("Length:", len(cache_tokens))

# 10
original_set = {1, 2, 3}
copied_set = original_set.copy()
copied_set.add(4)
print("Original Set:", original_set)
print("Copied Set:", copied_set)


# --- SECTION 2: MEDIUM & HARD PROBLEMS ---

# 11
dept_a_skills = {"SQL", "Excel", "Python"}
dept_b_skills = {"Python", "Power BI", "Tableau"}
all_skills = dept_a_skills | dept_b_skills
print("Union of Skills:", all_skills)

# 12
common_skills = dept_a_skills & dept_b_skills
print("Intersection of Skills:", common_skills)

# 13
dept_a_only = dept_a_skills - dept_b_skills
print("Skills only in Dept A:", dept_a_only)

# 14
symmetric_diff = dept_a_skills ^ dept_b_skills
print("Symmetric Difference:", symmetric_diff)

# 15
master_inventory = {"ItemA", "ItemB", "ItemC", "ItemD"}
sold_items = {"ItemB", "ItemD"}
master_inventory.difference_update(sold_items)
print("Remaining Master Inventory:", master_inventory)

# 16
required_permissions = {"read", "write"}
user_permissions = {"read", "write", "execute", "admin"}
print("Is Subset?:", required_permissions.issubset(user_permissions))

# 17
print("Is Superset?:", user_permissions.issuperset(required_permissions))

# 18
blacklisted_ips = {"10.0.0.5", "10.0.0.6"}
incoming_ips = {"192.168.1.10", "192.168.1.11"}
print("Are IPs disjoint?:", blacklisted_ips.isdisjoint(incoming_ips))

# 19
raw_user_ids = [101, 105, 102, 101, 108, 105, 102]
clean_user_ids = list(set(raw_user_ids))
print("Deduplicated List:", clean_user_ids)

# 20
newsletter_subscribers = {"a@test.com", "b@test.com", "c@test.com"}
promo_subscribers = {"b@test.com", "c@test.com", "d@test.com"}
total_unique_customers = len(newsletter_subscribers | promo_subscribers)
both_subscribed = len(newsletter_subscribers & promo_subscribers)
print("Total Unique Customers:", total_unique_customers)
print("Subscribed to Both:", both_subscribed)