# --- SECTION 1: SIMPLE PROBLEMS ---

# 1
student_id = 1042
print(student_id)

# 2
customer_name = "Sarah Smith"
print("Welcome, " + customer_name)

# 3
item_price = 49.99
print(type(item_price))  # <class 'float'>

# 4
is_active = True
print(type(is_active))  # <class 'bool'>

# 5
sku = "SKU-9921"
print(type(sku))

# 6
quantity = 5
unit_price = 15
total_sales = quantity * unit_price
print(total_sales)

# 7
monthly_salary = 4500
annual_salary = monthly_salary * 12
print(annual_salary)

# 8
cost_price = 30
selling_price = 50
profit = selling_price - cost_price
print(profit)

# 9
average_sales = (100 + 150 + 200) / 3
print(average_sales)

# 10
subtotal = 200
tax_rate = 0.08
tax_amount = subtotal * tax_rate
final_total = subtotal + tax_amount
print(final_total)

# 11
city = "Chicago"
state = "IL"
location = city + ", " + state
print(location)

# 12
dash = "-"
print(dash * 30)

# 13
age_str = "28"
age_int = int(age_str)
print(age_int)

# 14
revenue = 1250.50
revenue_display = "$" + str(revenue)
print(revenue_display)

# 15
current_inventory = 50
is_out_of_stock = (current_inventory == 0)
print(is_out_of_stock)


# --- SECTION 2: MEDIUM PROBLEMS ---

# 16
original_price = 120
discount_rate = 0.15
discount_amount = original_price * discount_rate
discounted_price = original_price - discount_amount
print(discounted_price)

# 17
revenue = 10000
cost = 6000
profit_margin_percentage = ((revenue - cost) / revenue) * 100
print(profit_margin_percentage)

# 18
item_total = 3 * 25
shipping = 5.99
tax = item_total * 0.06
grand_total = item_total + shipping + tax
print(grand_total)

# 19
q1, q2, q3, q4 = 15000.50, 18200.00, 16400.75, 21000.25
total_annual_revenue = q1 + q2 + q3 + q4
quarterly_average = total_annual_revenue / 4
print(total_annual_revenue, quarterly_average)

# 20
base_salary = 3000
sales_volume = 45000
commission = sales_volume * 0.05
total_income = base_salary + commission
print(total_income)

# 21
total_revenue = 45000
total_orders = 600
aov = total_revenue / total_orders
print(aov)

# 22
total_units = 1200
total_transactions = 300
upt = total_units / total_transactions
print(upt)

# 23
total_visitors = 2500
conversions = 125
conversion_rate_percentage = (conversions / total_visitors) * 100
print(conversion_rate_percentage)

# 24
marketing_spend = 5000
new_customers = 200
cac = marketing_spend / new_customers
print(cac)

# 25
start_subscribers = 1000
churned_subscribers = 40
churn_rate_percentage = (churned_subscribers / start_subscribers) * 100
print(churn_rate_percentage)

# 26
total_minutes = 345
hours_float = total_minutes / 60
whole_hours = total_minutes // 60
print(hours_float, whole_hours)

# 27
total_seconds = 500
minutes = total_seconds // 60
remaining_seconds = total_seconds % 60
print(minutes, remaining_seconds)

# 28
celsius = 22.5
fahrenheit = (celsius * (9 / 5)) + 32
print(fahrenheit)

# 29
mb = 4.5
kb = mb * 1024
bytes_size = kb * 1024
print(bytes_size)

# 30
usd_amount = 250
exchange_rate = 0.92
eur_amount = usd_amount * exchange_rate
print(eur_amount)

# 31
transaction_id = 8492
last_digit = transaction_id % 10
print(last_digit)

# 32
metric_name = "Revenue"
value = 5000
report_line = "Metric: " + metric_name + " | Value: " + str(value)
print(report_line)

# 33
col1 = "Price"
col2 = "Quantity"
temp = col1
col1 = col2
col2 = temp
print(col1, col2)

# 34
exam_score = 85
project_score = 92
final_weighted_score = (exam_score * 0.60) + (project_score * 0.40)
print(final_weighted_score)

# 35
previous_users = 8000
current_users = 10400
growth_rate = ((current_users - previous_users) / previous_users) * 100
print(growth_rate)


# --- SECTION 3: HARD PROBLEMS ---

# 36
val = 15.6789123
truncated_val = int(val * 100) / 100
print(truncated_val)

# 37
principal = 5000
rate = 0.06
years = 3
final_amount = principal * ((1 + rate) ** years)
print(final_amount)

# 38
avg_purchase_value = 75.0
purchase_frequency_per_year = 4.0
average_customer_lifespan_years = 3.5
ltv = avg_purchase_value * purchase_frequency_per_year * average_customer_lifespan_years
print(ltv)

# 39
total_items = 1375
crate_capacity = 48
full_crates = total_items // crate_capacity
leftover_items = total_items % crate_capacity
print(full_crates, leftover_items)

# 40
quantity_bought = 120
is_eligible_for_discount = quantity_bought >= 100
# assuming logic calculation:
unit_price = 8 if is_eligible_for_discount else 10
total_cost = quantity_bought * unit_price
print(total_cost)

# 41
total_sec = 7384
hours = total_sec // 3600
remaining_after_hours = total_sec % 3600
minutes = remaining_after_hours // 60
seconds = remaining_after_hours % 60
print(hours, minutes, seconds)

# 42
gross_sales = 50000.0
returns = 2300.0
discounts = 1500.0
allowances = 800.0
net_sales = gross_sales - returns - discounts - allowances
return_ratio_pct = (returns / gross_sales) * 100
print(net_sales, return_ratio_pct)

# 43
m = 150.5
b = 2000
x = 12
projected_sales = (m * x) + b
print(projected_sales)

# 44
subtotal = 340.50
tip = subtotal * 0.18
total_bill = subtotal + tip
per_person = total_bill / 6
print(per_person)

# 45
future_value = 10000
discount_rate = 0.05
years = 5
pv = future_value / ((1 + discount_rate) ** years)
print(pv)

# 46
gb_rate_per_month = 0.023
tb_stored = 3.5
gb_stored = tb_stored * 1024
monthly_cost = gb_stored * gb_rate_per_month
annual_cost = monthly_cost * 12
print(annual_cost)

# 47
promoters = 280
passives = 140
detractors = 80
total_responses = promoters + passives + detractors
pct_promoters = (promoters / total_responses) * 100
pct_detractors = (detractors / total_responses) * 100
nps_score = pct_promoters - pct_detractors
print(nps_score)

# 48
total_sales = 1500000
millions = total_sales / 1000000
print("Total Sales: " + str(millions) + " Millions")

# 49
p1, p2 = 20, 25
q1, q2 = 1000, 800
pct_change_q = (q2 - q1) / q1
pct_change_p = (p2 - p1) / p1
elasticity = pct_change_q / pct_change_p
print(elasticity)

# 50
regular_hours = 40
overtime_hours = 8
hourly_rate = 25.0
regular_pay = regular_hours * hourly_rate
overtime_pay = overtime_hours * (hourly_rate * 1.5)
total_gross_pay = regular_pay + overtime_pay
print(total_gross_pay)

# 51
fixed_costs = 25000.0
price_per_unit = 50.0
variable_cost_per_unit = 30.0
break_even_units = fixed_costs / (price_per_unit - variable_cost_per_unit)
print(break_even_units)

# 52
liabilities = 150000
equity = 300000
debt_to_equity_ratio = liabilities / equity
summary = "Debt to Equity Ratio: " + str(debt_to_equity_ratio)
print(summary)