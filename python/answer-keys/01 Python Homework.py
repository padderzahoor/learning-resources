# --- SECTION 1: SIMPLE PROBLEMS ---

# 1
base_salary = 3200.50
print(type(base_salary))  # <class 'float'>

# 2
has_completed_training = True
print(type(has_completed_training))  # <class 'bool'>

# 3
val_str = "1500"
val_int = int(val_str)
print(val_int * 2)  # 3000

# 4
sales_count = 85
sales_float = float(sales_count)
print(sales_float)  # 85.0

# 5
rating = 4.8
rating_text = " Rating: " + str(rating)
print(rating_text)  # " Rating: 4.8"

# 6
visitor_count = 120
visitor_count += 1
print(visitor_count)  # 121

# 7
item_price = 45.0
item_price += 5.0
print(item_price)  # 50.0

# 8
total_units = 250
total_units -= 15
print(total_units)  # 235

# 9
points = 350
points *= 2
print(points)  # 700

# 10
duration = 40.0
duration /= 2
print(duration)  # 20.0

# 11
remainder_tickets = 145 % 6
print(remainder_tickets)  # 1

# 12
full_cases = 130 // 12
print(full_cases)  # 10

# 13
combinations = 2 ** 10
print(combinations)  # 1024

# 14
stock_count = 0
is_zero = stock_count == 0
print(is_zero)  # True

# 15
quarterly_revenue = 85000
target = 80000
exceeded = quarterly_revenue > target
print(exceeded)  # True

# 16
account_balance = -15.50
is_non_negative = account_balance >= 0
print(is_non_negative)  # False

# 17
customer_age = 22
has_id = True
can_enter = (customer_age >= 18) and has_id
print(can_enter)  # True

# 18
payment_method = "Card"
is_valid_method = (payment_method == "Cash") or (payment_method == "Card")
print(is_valid_method)  # True

# 19
is_disabled = False
is_enabled = not is_disabled
print(is_enabled)  # True


# --- SECTION 2: MEDIUM PROBLEMS ---

# 20
total_revenue = 125000.0
active_users = 2500
arpu = total_revenue / active_users
print(arpu)  # 50.0

# 21
cart_total = 42.50
cart_total += 3.50
is_above_40 = cart_total > 40.0
print(cart_total, is_above_40)  # 46.0, True

# 22
quantity_ordered = 75
customer_type = "Wholesale"
is_eligible = (quantity_ordered >= 50) and (customer_type == "Wholesale")
print(is_eligible)  # True

# 23
revenue = 15000
costs = 12500
net_profit = revenue - costs
is_profitable = net_profit > 0
print(net_profit, is_profitable)  # 2500, True

# 24
marketing_spend = 18000
new_customers = 450
cac = marketing_spend / new_customers
is_within_target = cac <= 50.0
print(cac, is_within_target)  # 40.0, True

# 25
store_a_sales = 4500
store_b_sales = 5200
has_difference = store_b_sales != store_a_sales
print(has_difference)  # True

# 26
P = 10000
r = 0.05
t = 4
future_val = P * ((1 + r) ** t)
print(future_val)  # 12155.0625

# 27
balance = 5000.0
balance *= 1.08
balance += 1200.0
print(balance)  # 6600.0

# 28
monthly_debt = 1200
monthly_income = 4000
dti_ratio = monthly_debt / monthly_income
is_healthy_dti = dti_ratio < 0.36
print(dti_ratio, is_healthy_dti)  # 0.3, True

# 29
credit_score = 710
is_approved_range = (credit_score > 650) and (credit_score < 850)
print(is_approved_range)  # True

# 30
operating_income = 32000
revenue = 128000
operating_margin = (operating_income / revenue) * 100
print(operating_margin)  # 25.0

# 31
total_seconds = 845
minutes = total_seconds // 60
remaining_seconds = total_seconds % 60
print(minutes, remaining_seconds)  # 14, 5

# 32
current_occupancy = 412
max_capacity = 500
capacity_used_pct = (current_occupancy / max_capacity) * 100
print(capacity_used_pct)  # 82.4

# 33
cpu_usage = 88.5
memory_usage = 96.2
trigger_alert = (cpu_usage > 90.0) or (memory_usage > 95.0)
print(trigger_alert)  # True

# 34
total_records = 1542
batch_size = 100
full_batches = total_records // batch_size
leftover_records = total_records % batch_size
print(full_batches, leftover_records)  # 15, 42

# 35
temperature_reading = 104.2
is_outlier = (temperature_reading < 32.0) or (temperature_reading > 100.0)
print(is_outlier)  # True


# --- SECTION 3: HARD PROBLEMS ---

# 36
amount = 7500.0
is_foreign_location = True
is_known_device = False
is_flagged = (amount > 10000.0) or ((amount > 5000.0) and is_foreign_location and (not is_known_device))
print(is_flagged)  # True

# 37
warehouse_stock = 2500
warehouse_stock -= 450
warehouse_stock -= 680
warehouse_stock += 1200
is_healthy_stock = warehouse_stock >= 2000
print(warehouse_stock, is_healthy_stock)  # 2570, True

# 38
annual_income = 68000
credit_score = 720
existing_defaults = 0
is_auto_approved = ((annual_income >= 60000) and (credit_score >= 700)) and (existing_defaults == 0)
print(is_auto_approved)  # True

# 39
ticket_priority = "High"
resolution_time_hours = 5.5
is_sla_breached = ((ticket_priority == "High") and (resolution_time_hours > 4.0)) or \
                  ((ticket_priority == "Normal") and (resolution_time_hours > 24.0))
print(is_sla_breached)  # True

# 40
regular_hours = 40.0
overtime_hours = 8.5
hourly_rate = 28.0
gross_pay = (regular_hours * hourly_rate) + (overtime_hours * hourly_rate * 1.5)
print(gross_pay)  # 1477.0

# 41
promoters = 310
passives = 120
detractors = 70
total_respondents = promoters + passives + detractors
pct_promoters = (promoters / total_respondents) * 100
pct_detractors = (detractors / total_respondents) * 100
nps_score = pct_promoters - pct_detractors
print(nps_score)  # 48.0

# 42
contract_years = 2
total_annual_volume = 125000
is_account_active = True
payment_delinquent = False
qualifies_discount = ((contract_years >= 3) or (total_annual_volume >= 100000)) and is_account_active and (not payment_delinquent)
print(qualifies_discount)  # True

# 43
execution_seconds = 12475
hours = execution_seconds // 3600
remaining_after_hours = execution_seconds % 3600
minutes = remaining_after_hours // 60
seconds = remaining_after_hours % 60
print(hours, minutes, seconds)  # 3, 27, 55

# 44
fixed_costs = 45000.0
price_per_unit = 120.0
variable_cost_per_unit = 70.0
unit_contribution_margin = price_per_unit - variable_cost_per_unit
breakeven_units = fixed_costs / unit_contribution_margin
print(breakeven_units)  # 900.0

# 45
quiz_score = 88.0
project_score = 94.0
exam_score = 82.0
final_score = (quiz_score * 0.20) + (project_score * 0.40) + (exam_score * 0.40)
is_distinction = final_score >= 85.0
print(final_score, is_distinction)  # 88.0, True

# 46
ad_revenue = 24500.0
ad_spend = 7000.0
roas = ad_revenue / ad_spend
roas_percentage = roas * 100
is_highly_profitable = roas >= 3.0
print(roas, is_highly_profitable)  # 3.5, True

# 47
tb_storage = 2.5
gb = tb_storage * 1024
mb = gb * 1024
kb = mb * 1024
bytes_capacity = kb * 1024
print(bytes_capacity)  # 2748779069440.0

# 48
inventory_value = 150000.0
holding_cost_rate = 0.18
warehouse_space_sqft = 2500
annual_holding_cost = inventory_value * holding_cost_rate
cost_per_sqft = annual_holding_cost / warehouse_space_sqft
print(cost_per_sqft)  # 10.8

# 49
p1, p2 = 50.0, 60.0
q1, q2 = 2000, 1500
pct_change_quantity = (q2 - q1) / q1
pct_change_price = (p2 - p1) / p1
price_elasticity = pct_change_quantity / pct_change_price
print(price_elasticity)  # -1.25

# 50
cpu_load = 74.2
memory_load = 81.5
disk_free_gb = 45.0
is_healthy = (cpu_load < 80.0) and (memory_load < 85.0) and (disk_free_gb >= 20.0)
print(is_healthy)  # True

# 51
principal = 8000.0
rate = 0.06
time_years = 5
simple_interest_total = principal + (principal * rate * time_years)
compound_interest_total = principal * ((1 + rate) ** time_years)
growth_difference = compound_interest_total - simple_interest_total
print(growth_difference)  # 225.796

# 52
total_usd_balance = 0.0
total_usd_balance += 1200.0
total_usd_balance += (850.0 * 1.08)
total_usd_balance += (400.0 * 1.27)
target_met = total_usd_balance >= 2500.0
print(total_usd_balance, target_met)  # 2626.0, True