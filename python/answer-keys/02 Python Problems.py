# --- SECTION 1: SIMPLE PROBLEMS ---

# 1
daily_revenue = float(input("Enter daily revenue: "))
if daily_revenue >= 1000.0:
    print("Target Reached")
else:
    print("Target Missed")

# 2
transaction_id = int(input("Enter transaction ID: "))
if transaction_id % 2 == 0:
    print("Even")
else:
    print("Odd")

# 3
stock_qty = int(input("Enter stock quantity: "))
if stock_qty == 0:
    print("Out of Stock")
else:
    print("In Stock")

# 4
score = float(input("Enter exam score: "))
if score >= 50.0:
    print("Passed")
else:
    print("Failed")

# 5
net_profit = float(input("Enter net profit: "))
if net_profit > 0:
    print("Profitable")
elif net_profit == 0:
    print("Breakeven")
else:
    print("Loss")

# 6
cart_total = float(input("Enter cart total: "))
if cart_total < 50.0:
    cart_total += 5.0
print("Final Total:", cart_total)

# 7
user_age = int(input("Enter user age: "))
if user_age >= 18:
    print("Registration Allowed")
else:
    print("Must be 18 or older")

# 8
cold_room_temp = float(input("Enter room temp: "))
if cold_room_temp > 8.0:
    print("ALERT: Temperature too high!")

# 9
bill_amount = float(input("Enter bill amount: "))
if bill_amount >= 100.0:
    bill_amount *= 0.90
print("Final Bill:", bill_amount)

# 10
hours_worked = float(input("Enter hours worked: "))
if hours_worked > 40.0:
    print("Overtime Eligible")
else:
    print("Regular Hours")

# 11
order_value = float(input("Enter order value: "))
is_member = int(input("Is member (1 for Yes, 0 for No): "))
if order_value >= 45.0 or is_member == 1:
    print("Free Delivery")

# 12
failed_logins = int(input("Enter failed logins: "))
if failed_logins >= 3:
    print("Account Locked")
else:
    print("Attempts Remaining")

# 13
order_qty = int(input("Enter order quantity: "))
if order_qty < 10:
    print("Minimum order is 10 units")
else:
    print("Order Accepted")

# 14
age = int(input("Enter age: "))
if age < 12:
    print("Child Ticket")
elif age >= 65:
    print("Senior Ticket")
else:
    print("Standard Ticket")

# 15
total_sales = float(input("Enter total sales: "))
num_transactions = int(input("Enter number of transactions: "))
if num_transactions != 0:
    print("AOV:", total_sales / num_transactions)
else:
    print("Transactions cannot be zero")


# --- SECTION 2: MEDIUM PROBLEMS ---

# 16
spend = float(input("Enter yearly spend: "))
if spend >= 10000:
    print("Status: Diamond")
elif spend >= 5000:
    print("Status: Gold")
elif spend >= 1000:
    print("Status: Silver")
else:
    print("Status: Bronze")

# 17
score = int(input("Enter score (0-100): "))
if score >= 90:
    print("Performance: Outstanding")
elif score >= 75:
    print("Performance: Exceeds Expectations")
elif score >= 50:
    print("Performance: Meets Expectations")
else:
    print("Performance: Below Expectations")

# 18
purchase_price = float(input("Enter purchase price: "))
if purchase_price <= 100.0:
    tax_rate = 0.0
elif purchase_price <= 500.0:
    tax_rate = 0.05
else:
    tax_rate = 0.10
tax_amount = purchase_price * tax_rate
grand_total = purchase_price + tax_amount
print("Grand Total:", grand_total)

# 19
weight_kg = float(input("Enter weight in kg: "))
height_m = float(input("Enter height in meters: "))
bmi = weight_kg / (height_m ** 2)
if bmi < 18.5:
    print("Category: Underweight")
elif bmi < 25.0:
    print("Category: Normal weight")
elif bmi < 30.0:
    print("Category: Overweight")
else:
    print("Category: Obese")

# 20
income = float(input("Enter taxable income: "))
if income <= 25000.0:
    tax = 0.0
elif income <= 75000.0:
    tax = income * 0.15
else:
    tax = income * 0.28
print("Total Tax Liability:", tax)

# 21
annual_revenue = float(input("Enter annual revenue: "))
credit_score = int(input("Enter credit score: "))
if annual_revenue >= 75000.0 and credit_score >= 700:
    print("Approved")
elif annual_revenue >= 75000.0 or credit_score >= 750:
    print("Conditional Review")
else:
    print("Rejected")

# 22
current_stock = int(input("Enter current stock: "))
daily_burn_rate = int(input("Enter daily burn rate: "))
if current_stock == 0:
    print("Priority 1: Immediate Restock")
elif current_stock / daily_burn_rate <= 3:
    print("Priority 2: High Reorder Risk")
else:
    print("Priority 3: Stock Levels Healthy")

# 23
weight_kg = float(input("Enter weight in kg: "))
is_express = int(input("Express (1 for Yes, 0 for No): "))
shipping = 10.0
if weight_kg > 20.0:
    shipping += 25.0
if is_express == 1:
    shipping += 15.0
print("Total Shipping Cost:", shipping)

# 24
day_code = int(input("Enter day code (1-7): "))
hour = int(input("Enter hour (0-23): "))
if day_code == 6 or day_code == 7:
    print("Closed: Weekend")
elif hour >= 9 and hour < 18:
    print("Open: Business Hours")
else:
    print("Closed: After Hours")

# 25
missing_values_count = int(input("Enter missing values count: "))
duplicate_rows_count = int(input("Enter duplicate rows count: "))
if missing_values_count == 0 and duplicate_rows_count == 0:
    print("Data Quality: Pristine")
elif missing_values_count <= 10 and duplicate_rows_count <= 5:
    print("Data Quality: Acceptable")
else:
    print("Data Quality: Unusable")

# 26
usd_amount = float(input("Enter USD amount: "))
selection = int(input("Select target currency (1 for EUR, 2 for GBP): "))
if selection == 1:
    print("Converted EUR:", usd_amount * 0.92)
elif selection == 2:
    print("Converted GBP:", usd_amount * 0.78)
else:
    print("Invalid Selection")

# 27
days_since_purchase = int(input("Enter days since purchase: "))
is_sealed = int(input("Is sealed (1 for Yes, 0 for No): "))
if days_since_purchase <= 30 and is_sealed == 1:
    print("Eligible for Full Cash Refund")
elif days_since_purchase <= 30 and is_sealed == 0:
    print("Eligible for Store Credit Only")
else:
    print("Ineligible for Return")

# 28
kwh_units = float(input("Enter kWh units: "))
if kwh_units <= 100:
    cost = kwh_units * 0.12
else:
    cost = (100 * 0.12) + ((kwh_units - 100) * 0.20)
print("Total Electricity Cost:", cost)

# 29
visitor_age = int(input("Enter visitor age: "))
if visitor_age < 6:
    print("Price is $0")
elif visitor_age <= 18:
    print("Price is $12")
elif visitor_age <= 64:
    print("Price is $25")
else:
    print("Price is $15")

# 30
code = int(input("Enter 4-digit code: "))
if code == 1234 or code == 0000:
    print("Security Risk: Unsafe Code")
elif code < 1000 or code > 9999:
    print("Error: Code Must Be 4 Digits")
else:
    print("Code Saved")

# 31
monthly_sales = float(input("Enter monthly sales: "))
if monthly_sales < 15000.0:
    commission = monthly_sales * 0.03
elif monthly_sales < 35000.0:
    commission = monthly_sales * 0.07
else:
    commission = monthly_sales * 0.12
print("Commission Earnings:", commission)

# 32
ram_usage_pct = float(input("Enter RAM usage %: "))
if ram_usage_pct < 60.0:
    print("Normal Utilization")
elif ram_usage_pct < 85.0:
    print("Warning: Elevated Memory Usage")
elif ram_usage_pct <= 100.0:
    print("Critical: High Memory Pressure")
else:
    print("Invalid Reading")

# 33
days_remaining = int(input("Enter days remaining: "))
if days_remaining <= 0:
    print("Status: Expired")
elif days_remaining <= 5:
    print("Status: Urgent Renewal Needed")
else:
    print("Status: Active")

# 34
chest = float(input("Enter chest circumference: "))
if chest < 38.0:
    print("Recommended: S")
elif chest < 42.0:
    print("Recommended: M")
elif chest < 46.0:
    print("Recommended: L")
else:
    print("Recommended: XL")

# 35
units_purchased = int(input("Enter units purchased: "))
if units_purchased < 20:
    price_per_unit = 15
elif units_purchased < 100:
    price_per_unit = 12
else:
    price_per_unit = 9
print("Total Order Cost:", units_purchased * price_per_unit)


# --- SECTION 3: HARD PROBLEMS ---

# 36
hours_worked = float(input("Enter hours worked: "))
hourly_rate = float(input("Enter hourly rate: "))
worked_weekend = int(input("Worked weekend (1 for Yes, 0 for No): "))

if worked_weekend == 1:
    gross_pay = hours_worked * (hourly_rate * 2.0)
else:
    if hours_worked > 40.0:
        gross_pay = (40.0 * hourly_rate) + ((hours_worked - 40.0) * (hourly_rate * 1.5))
    else:
        gross_pay = hours_worked * hourly_rate
print("Gross Pay:", gross_pay)

# 37
issue_severity = int(input("Severity (1-3): "))
is_enterprise_client = int(input("Enterprise (1 for Yes, 0 for No): "))

if issue_severity == 3:
    if is_enterprise_client == 1:
        print("Route to Dedicated Account Engineer (15-min SLA)")
    else:
        print("Route to Priority Escalation Team (1-hour SLA)")
elif issue_severity == 2:
    print("Route to Standard Support Queue (4-hour SLA)")
else:
    print("Route to Help Center Self-Service")

# 38
current_credit_limit = float(input("Enter current credit limit: "))
average_monthly_spend = float(input("Enter avg monthly spend: "))
delinquency_count = int(input("Enter delinquency count: "))

if delinquency_count > 0:
    current_credit_limit *= 0.85
elif average_monthly_spend >= current_credit_limit * 0.75:
    current_credit_limit *= 1.25
print("Updated Credit Limit:", current_credit_limit)

# 39
item_base_cost = float(input("Enter base cost: "))
days_in_warehouse = int(input("Enter days in warehouse: "))

if days_in_warehouse > 365:
    selling_price = item_base_cost * 0.60
elif days_in_warehouse > 180:
    selling_price = item_base_cost * 0.85
else:
    selling_price = item_base_cost * 1.40
print("Selling Price:", selling_price)

# 40
active_users = int(input("Enter active users: "))
required_db_gb = float(input("Enter required DB (GB): "))

if active_users <= 100 and required_db_gb <= 20.0:
    print("Plan: Starter Tier ($10/mo)")
elif active_users <= 1000 and required_db_gb <= 100.0:
    print("Plan: Growth Tier ($50/mo)")
elif active_users > 1000 or required_db_gb > 100.0:
    print("Plan: Enterprise Scale ($250/mo)")

# 41
store_1_stock = int(input("Store 1 stock: "))
store_2_stock = int(input("Store 2 stock: "))
requested_units = int(input("Requested units: "))

if store_1_stock >= requested_units:
    store_1_stock -= requested_units
    store_2_stock += requested_units
    print("Transfer Complete. Store 1:", store_1_stock, "| Store 2:", store_2_stock)
else:
    print("Transfer Denied: Store 1 stock insufficient")

# 42
transaction_usd = float(input("Transaction USD: "))
is_ip_foreign = int(input("Foreign IP (1 for Yes, 0 for No): "))
is_device_unrecognized = int(input("Unrecognized device (1 for Yes, 0 for No): "))

risk_score = 0
if transaction_usd > 5000.0:
    risk_score += 40
if is_ip_foreign == 1:
    risk_score += 30
if is_device_unrecognized == 1:
    risk_score += 30

if risk_score >= 70:
    print("STATUS: BLOCKED")
elif risk_score >= 40:
    print("STATUS: HOLD FOR REVIEW")
else:
    print("STATUS: APPROVED")

# 43
assessed_value = float(input("Assessed property value: "))
zone_type = int(input("Zone type (1-Res, 2-Comm, 3-Ind): "))

if zone_type == 1:
    if assessed_value < 250000.0:
        tax_rate = 0.006
    else:
        tax_rate = 0.012
elif zone_type == 2:
    tax_rate = 0.022
else:
    tax_rate = 0.028

tax_owed = assessed_value * tax_rate
print("Property Tax Owed:", tax_owed)

# 44
cart_subtotal = float(input("Cart subtotal: "))
promo_code_applied = int(input("SAVE20 promo applied (1 for Yes, 0 for No): "))
wallet_balance = float(input("Wallet balance: "))

if promo_code_applied == 1:
    cart_subtotal -= 20.0

if wallet_balance >= cart_subtotal:
    wallet_balance -= cart_subtotal
    print("Payment Successful. Remaining Balance:", wallet_balance)
else:
    print("Payment Declined: Insufficient Wallet Balance")

# 45
tenure_years = int(input("Tenure years: "))
met_sales_quota = int(input("Met quota (1 for Yes, 0 for No): "))

if met_sales_quota == 1:
    if tenure_years >= 5:
        bonus = 12000
    else:
        bonus = 6000
else:
    if tenure_years >= 5:
        bonus = 1500
    else:
        bonus = 0
print("Calculated Bonus:", bonus)

# 46
season_code = int(input("Season (1 for Peak, 2 for Off-Peak): "))
room_tier = int(input("Room tier (1 for Standard, 2 for Executive): "))
nights_booked = int(input("Nights booked: "))

if room_tier == 1:
    nightly_rate = 120.0
else:
    nightly_rate = 220.0

if season_code == 1:
    nightly_rate *= 1.40

total_cost = nights_booked * nightly_rate
print("Total Booking Cost:", total_cost)

# 47
exam_percentage = float(input("Exam %: "))
attendance_percentage = float(input("Attendance %: "))

if attendance_percentage < 75.0:
    print("Disqualified: Low Attendance")
else:
    if exam_percentage >= 90.0:
        print("Grade: Passed with Honors")
    elif exam_percentage >= 60.0:
        print("Grade: Passed")
    else:
        print("Grade: Failed Exam")

# 48
pct_score = float(input("Enter percentage score: "))
if pct_score < 0.0 or pct_score > 100.0:
    print("Data Entry Error: Value out of bounds (0-100)")
else:
    print("Valid Score Saved")

# 49
renter_age = int(input("Renter age: "))
rental_days = int(input("Rental days: "))
daily_rate = 45.0

if renter_age < 25:
    daily_rate += 18.0

total_rental_cost = rental_days * daily_rate
print("Total Rental Cost:", total_rental_cost)

# 50
ad_spend = float(input("Ad spend: "))
gross_revenue = float(input("Gross revenue: "))

if ad_spend == 0.0:
    print("Invalid Input: Spend cannot be zero")
else:
    roi = ((gross_revenue - ad_spend) / ad_spend) * 100
    if roi > 120.0:
        print("Campaign: High Return")
    elif roi >= 0.0:
        print("Campaign: Profitable / Breakeven")
    else:
        print("Campaign: Unprofitable")

# 51
cubic_meters_used = float(input("Cubic meters used: "))
fixed_fee = 12.0

if cubic_meters_used <= 30.0:
    usage_cost = cubic_meters_used * 0.80
else:
    usage_cost = (30.0 * 0.80) + ((cubic_meters_used - 30.0) * 1.50)

print("Total Water Bill:", fixed_fee + usage_cost)

# 52
item_weight_kg = float(input("Item weight in kg: "))
is_hazardous_mat = int(input("Is hazardous (1 for Yes, 0 for No): "))

if is_hazardous_mat == 1:
    print("Routing: Secure Chemical Vault (Zone C)")
else:
    if item_weight_kg > 250.0:
        print("Routing: Heavy Goods Rack (Zone A)")
    else:
        print("Routing: Standard Shelving (Zone B)")