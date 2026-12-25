# Topics Covered in this Exercise:

1.  Python Basics & Syntax

2.  Variables & Variable Naming

3.  Data Types (int, float, str, bool)

4.  Operators:

    - **Arithmetic:** +, -, \*, /, //, %, \*\*

    - **Comparison:** ==, !=, \>, \<, \>=, \<=

    - **Logical:** and, or, not

    - **Assignment:** =, +=, -=, \*=, /=, //=, %=

5.  Dynamic User Input (input()) & Type Casting (int(), float())

6.  Conditional Logic (if, elif, else, Nested Conditions, Combined Expressions)

# Section 1: Simple Problems (Warm-ups & Core Mechanics)

*Focus: Single inputs, direct mathematical transformations, and basic* if-else *branching.*

## Basic Input & Branching

1.  **Sales Goal Inspector:** Ask the user to input their daily_revenue (float). If daily_revenue \>= 1000.0, print "Target Reached". Otherwise, print "Target Missed".

2.  **Even or Odd ID:** Ask the user for an integer transaction_id. Use % 2 to determine and print whether the ID is "Even" or "Odd".

3.  **Inventory Out-of-Stock Flag:** Ask the user to input stock_qty (int). If stock_qty == 0, print "Out of Stock". Otherwise, print "In Stock".

4.  **Passing Grade Validator:** Prompt for an exam score (0 to 100). If score \>= 50.0, print "Passed". Otherwise, print "Failed".

5.  **Positive or Negative Profit:** Ask for net_profit (float). If net_profit \> 0, print "Profitable". Elif net_profit == 0, print "Breakeven". Else, print "Loss".

## Operator Updates & Simple Adjustments

6.  **Apply Shipping Surcharge:** Prompt the user for cart_total (float). If cart_total \< 50.0, add a flat \$5.00 shipping charge (cart_total += 5.0). Print the final amount.

7.  **Age Threshold for Account Registration:** Prompt for user_age (int). If user_age \>= 18, print "Registration Allowed". Otherwise, print "Must be 18 or older".

8.  **Temperature Storage Alert:** Prompt for cold_room_temp (float). If cold_room_temp \> 8.0, print "ALERT: Temperature too high!".

9.  **Simple Discount Application:** Prompt for bill_amount (float). If bill_amount \>= 100.0, apply a 10% discount (bill_amount \*= 0.90). Print the adjusted bill.

10. **Overtime Work Hours Flag:** Prompt for hours_worked (float). If hours_worked \> 40.0, print "Overtime Eligible". Otherwise, print "Regular Hours".

## Basic Multi-Condition Checks

11. **Free Delivery Qualifier:** Prompt for order_value (float) and is_member (1 for True, 0 for False). If order_value \>= 45.0 OR is_member == 1, print "Free Delivery".

12. **Login Attempt Lockdown:** Prompt for failed_logins (int). If failed_logins \>= 3, print "Account Locked". Otherwise, print "Attempts Remaining".

13. **Minimum Order Quantity:** Prompt for order_qty (int). If order_qty \< 10, print "Minimum order is 10 units". Otherwise, print "Order Accepted".

14. **Customer Category Flag:** Prompt for age (int). If age \< 12, print "Child Ticket". Elif age \>= 65, print "Senior Ticket". Else, print "Standard Ticket".

15. **Safe Division Checker:** Ask the user for total_sales (float) and num_transactions (int). If num_transactions != 0, calculate and print aov = total_sales / num_transactions. Else, print "Transactions cannot be zero".

# Section 2: Medium Problems (Multi-Branch Rules & Data Analysis Scenarios)

*Focus: Combining relational and logical operators (*and*,* or*,* not*), nested* if-elif-else *structures, and interactive calculations.*

## Tiered Systems & Categorization

16. **Customer Loyalty Status Tier:** Prompt the user for their total yearly spend (float).

    - Spend $\geq 10000$: Print "Status: Diamond"

    - Spend $\geq 5000$: Print "Status: Gold"

    - Spend $\geq 1000$: Print "Status: Silver"

    - Else: Print "Status: Bronze"

17. **Performance Evaluation Grading:** Prompt a manager to input a score from 0 to 100.

    - Score $\geq 90$: Print "Performance: Outstanding"

    - Score $\geq 75$: Print "Performance: Exceeds Expectations"

    - Score $\geq 50$: Print "Performance: Meets Expectations"

    - Else: Print "Performance: Below Expectations"

18. **Graduated Sales Tax Calculator:** Ask for purchase_price (float).

    - If price $\leq 100.0$: Tax rate is 0%

    - Elif price $\leq 500.0$: Tax rate is 5%

    - Else: Tax rate is 10%

> Calculate tax amount, add it to purchase_price, and print the grand total.

19. **Body Mass Index (BMI) Health Screener:** Prompt for weight_kg (float) and height_m (float). Calculate $BMI = \frac{\text{weight}}{\text{height}^{2}}$.

    - $BMI < 18.5$: Print "Category: Underweight"

    - $BMI < 25.0$: Print "Category: Normal weight"

    - $BMI < 30.0$: Print "Category: Overweight"

    - Else: Print "Category: Obese"

20. **Income Tax Bracket Screener:** Prompt for annual taxable income (float).

    - Income $\leq 25000.0$: Tax is \$0

    - Income $\leq 75000.0$: Tax is 15% of income

    - Else: Tax is 28% of income

> Compute and print the total tax liability.

## Multi-Factor Decisions & Combined Conditions

21. **Commercial Loan Screening:** Prompt for annual_revenue (float) and credit_score (int).

    - If annual_revenue \>= 75000.0 AND credit_score \>= 700: Print "Approved"

    - Elif annual_revenue \>= 75000.0 OR credit_score \>= 750: Print "Conditional Review"

    - Else: Print "Rejected"

22. **Warehouse Restock Priority System:** Prompt for current_stock (int) and daily_burn_rate (int).

    - If current_stock == 0: Print "Priority 1: Immediate Restock"

    - Elif current_stock / daily_burn_rate \<= 3: Print "Priority 2: High Reorder Risk"

    - Else: Print "Priority 3: Stock Levels Healthy"

23. **Freight Shipping Fee Matrix:** Prompt for weight_kg (float) and is_express (1 for Yes, 0 for No).

    - Base shipping = \$10.0

    - If weight_kg \> 20.0, add \$25.0 to shipping.

    - If is_express == 1, add \$15.0 to shipping.

> Print total shipping cost.

24. **Office Availability Screener:** Prompt for day_code (1 for Mon, 2 for Tue, ..., 6 for Sat, 7 for Sun) and hour (0 to 23).

    - If day_code == 6 OR day_code == 7: Print "Closed: Weekend"

    - Elif hour \>= 9 AND hour \< 18: Print "Open: Business Hours"

    - Else: Print "Closed: After Hours"

25. **Dataset Integrity Checker:** Prompt for missing_values_count (int) and duplicate_rows_count (int).

    - If missing_values_count == 0 AND duplicate_rows_count == 0: Print "Data Quality: Pristine"

    - Elif missing_values_count \<= 10 AND duplicate_rows_count \<= 5: Print "Data Quality: Acceptable"

    - Else: Print "Data Quality: Unusable"

## Numerical Transformations & Financial Metrics

26. **Multi-Currency Unit Conversion:** Prompt for an amount in USD (float) and a target currency selection (1 for EUR at 0.92, 2 for GBP at 0.78).

    - If selection is 1: Print converted EUR amount.

    - Elif selection is 2: Print converted GBP amount.

    - Else: Print "Invalid Selection".

27. **E-Commerce Return Authorization:** Prompt for days_since_purchase (int) and is_sealed (1 for Yes, 0 for No).

    - If days_since_purchase \<= 30 AND is_sealed == 1: Print "Eligible for Full Cash Refund"

    - Elif days_since_purchase \<= 30 AND is_sealed == 0: Print "Eligible for Store Credit Only"

    - Else: Print "Ineligible for Return"

28. **Utility Consumption Billing Matrix:** Prompt for kwh_units (float).

    - First 100 units cost \$0.12 per unit.

    - Units above 100 cost \$0.20 per unit.

> Calculate and print the total electricity cost.

29. **Age-Based Event Admission:** Prompt for visitor_age (int).

    - Age $< 6$: Price is \$0

    - Age $\leq 18$: Price is \$12

    - Age $\leq 64$: Price is \$25

    - Else: Price is \$15

30. **Passcode Validation Check:** Prompt for a 4-digit numerical code (int).

    - If code == 1234 OR code == 0000: Print "Security Risk: Unsafe Code"

    - Elif code \< 1000 OR code \> 9999: Print "Error: Code Must Be 4 Digits"

    - Else: Print "Code Saved"

31. **Sales Rep Commission Calculator:** Prompt for monthly_sales (float).

    - Sales $< 15000.0$: Commission = 3%

    - Sales $< 35000.0$: Commission = 7%

    - Sales $\geq 35000.0$: Commission = 12%

> Compute and print commission earnings.

32. **Server Memory Threshold Checker:** Prompt for ram_usage_pct (float).

    - ram_usage_pct \< 60.0: Print "Normal Utilization"

    - ram_usage_pct \< 85.0: Print "Warning: Elevated Memory Usage"

    - ram_usage_pct \<= 100.0: Print "Critical: High Memory Pressure"

    - Else: Print "Invalid Reading"

33. **Subscription Expiration Reminder:** Prompt for days_remaining (int).

    - If days_remaining \<= 0: Print "Status: Expired"

    - Elif days_remaining \<= 5: Print "Status: Urgent Renewal Needed"

    - Else: Print "Status: Active"

34. **Apparel Size Recommender:** Prompt for chest_circumference_inches (float).

    - Size $< 38.0$: Print "Recommended: S"

    - Size $< 42.0$: Print "Recommended: M"

    - Size $< 46.0$: Print "Recommended: L"

    - Else: Print "Recommended: XL"

35. **Bulk Purchase Wholesale Pricing:** Prompt for units_purchased (int).

    - $1\text{--}19$ units: \$15 each

    - $20\text{--}99$ units: \$12 each

    - $100 +$ units: \$9 each

> Calculate total order cost (units \* price_per_unit).

# Section 3: Hard Problems (Multi-Layered Conditions, Nested Logic & Financial Models)

*Focus: Deeply nested decision blocks, multi-step pipeline adjustments, dynamic logical flags, and combined business rules.*

36. **Overtime & Weekend Pay Multiplier Pipeline:**

    - Prompt for hours_worked (float), hourly_rate (float), and worked_weekend (1 for Yes, 0 for No).

    - If worked_weekend == 1: Pay rate multiplier is $2.0 \times$ for ALL hours.

    - Else: Standard rate for first 40 hours, $1.5 \times$ for hours above 40.

> Calculate total gross pay.

37. **Technical Support Escalation Routing:**

    - Prompt for issue_severity (1 for Low, 2 for Med, 3 for High) and is_enterprise_client (1 for Yes, 0 for No).

    - If issue_severity == 3:

      - If is_enterprise_client == 1: Print "Route to Dedicated Account Engineer (15-min SLA)"

      - Else: Print "Route to Priority Escalation Team (1-hour SLA)"

    - Elif issue_severity == 2: Print "Route to Standard Support Queue (4-hour SLA)"

    - Else: Print "Route to Help Center Self-Service"

38. **Automatic Credit Line Adjustment:**

    - Prompt for current_credit_limit (float), average_monthly_spend (float), and delinquency_count (int).

    - If delinquency_count \> 0: Reduce limit by 15% (\*= 0.85).

    - Elif average_monthly_spend \>= current_credit_limit \* 0.75: Increase limit by 25% (\*= 1.25).

    - Else: Leave limit unchanged.

> Print updated credit limit.

39. **Inventory Clearance Pricing Pipeline:**

    - Prompt for item_base_cost (float) and days_in_warehouse (int).

    - If days_in_warehouse \> 365: Price is set to 60% of base cost (item_base_cost \* 0.60).

    - Elif days_in_warehouse \> 180: Price is set to 85% of base cost (item_base_cost \* 0.85).

    - Else: Price is set to base cost + 40% margin (item_base_cost \* 1.40).

> Print calculated selling price.

40. **Cloud Hosting Tier Selection Assistant:**

    - Prompt for active_users (int) and required_db_gb (float).

    - If active_users \<= 100 AND required_db_gb \<= 20.0: Print "Plan: Starter Tier (\$10/mo)"

    - Elif active_users \<= 1000 AND required_db_gb \<= 100.0: Print "Plan: Growth Tier (\$50/mo)"

    - Elif active_users \> 1000 OR required_db_gb \> 100.0: Print "Plan: Enterprise Scale (\$250/mo)"

41. **Inter-Store Inventory Transfer System:**

    - Prompt for store_1_stock (int), store_2_stock (int), and requested_units (int).

    - Check if store_1_stock \>= requested_units.

    - If True: Update stock (store_1_stock -= requested_units, store_2_stock += requested_units) and print "Transfer Complete".

    - Else: Print "Transfer Denied: Store 1 stock insufficient".

42. **Automated Fraud Risk Scoring System:**

    - Prompt for transaction_usd (float), is_ip_foreign (1 for Yes, 0 for No), and is_device_unrecognized (1 for Yes, 0 for No).

    - Initialize risk_score = 0.

    - If transaction_usd \> 5000.0: Add 40 to risk_score.

    - If is_ip_foreign == 1: Add 30 to risk_score.

    - If is_device_unrecognized == 1: Add 30 to risk_score.

    - Evaluate: If risk_score \>= 70, print "STATUS: BLOCKED". Elif risk_score \>= 40, print "STATUS: HOLD FOR REVIEW". Else, print "STATUS: APPROVED".

43. **Nested Real Estate Property Tax Assessor:**

    - Prompt for assessed_value (float) and zone_type (1 for Residential, 2 for Commercial, 3 for Industrial).

    - If zone_type == 1:

      - Value $< 250000.0$: Tax rate = 0.6%

      - Else: Tax rate = 1.2%

    - Elif zone_type == 2: Tax rate = 2.2%

    - Else (zone_type == 3): Tax rate = 2.8%

> Compute and print property tax owed.

44. **Checkout Discount Code & Balance Validation:**

    - Prompt for cart_subtotal (float), promo_code_applied (1 for SAVE20, 0 for None), and wallet_balance (float).

    - If promo_code_applied == 1: Deduct \$20.0 from cart_subtotal.

    - Next, check if wallet_balance \>= cart_subtotal:

      - If True: Deduct cart_subtotal from wallet_balance and print "Payment Successful".

      - Else: Print "Payment Declined: Insufficient Wallet Balance".

45. **Annual Performance Bonus Evaluator:**

    - Prompt for tenure_years (int) and met_sales_quota (1 for Yes, 0 for No).

    - If met_sales_quota == 1:

      - If tenure_years \>= 5: Bonus = \$12000

      - Else: Bonus = \$6000

    - Else:

      - If tenure_years \>= 5: Bonus = \$1500

      - Else: Bonus = \$0

> Print calculated bonus amount.

46. **Hospitality Nightly Pricing & Seasonal Surcharge:**

    - Inputs: season_code (1 for Peak, 2 for Off-Peak), room_tier (1 for Standard, 2 for Executive), and nights_booked (int).

    - Base rates per night: Standard = \$120.0, Executive = \$220.0.

    - If season_code == 1, add a 40% surcharge ($1.40 \times$) to the base nightly rate.

> Calculate total booking cost (nights_booked \* final_nightly_rate).

47. **Academic Honors & Minimum Attendance Screener:**

    - Prompt for exam_percentage (float) and attendance_percentage (float).

    - If attendance_percentage \< 75.0: Print "Disqualified: Low Attendance".

    - Else:

      - Exam $\geq 90.0$: Print "Grade: Passed with Honors"

      - Exam $\geq 60.0$: Print "Grade: Passed"

      - Else: Print "Grade: Failed Exam"

48. **Data Entry Percentage Range Safeguard:**

    - Prompt user for pct_score (float).

    - If pct_score \< 0.0 OR pct_score \> 100.0: Print "Data Entry Error: Value out of bounds (0-100)".

    - Else: Print "Valid Score Saved".

49. **Car Fleet Rental Rate Calculator:**

    - Prompt for renter_age (int) and rental_days (int).

    - Base rate = \$45 per day.

    - If renter_age \< 25: Add a \$18 per day underage fee.

> Calculate total rental cost (rental_days \* daily_rate).

50. **Ad Campaign ROI Categorizer:**

    - Prompt for ad_spend (float) and gross_revenue (float).

    - If ad_spend == 0.0: Print "Invalid Input: Spend cannot be zero"

    - Else: Calculate $ROI = \frac{\text{gross\_revenue} - \text{ad\_spend}}{\text{ad\_spend}} \times 100$.

      - $ROI > 120.0$: Print "Campaign: High Return"

      - $ROI \geq 0.0$: Print "Campaign: Profitable / Breakeven"

      - Else: Print "Campaign: Unprofitable"

51. **Utility Tiered Water Tariff System:**

    - Prompt for cubic_meters_used (float).

    - Fixed infrastructure fee = \$12.0.

    - First 30 cubic meters: \$0.80 per cubic meter.

    - Volume above 30 cubic meters: \$1.50 per cubic meter.

> Calculate total water bill (fixed_fee + usage_cost).

52. **Warehouse Storage Hazardous Material Allocation Matrix:**

    - Prompt for item_weight_kg (float) and is_hazardous_mat (1 for Yes, 0 for No).

    - If is_hazardous_mat == 1:

      - Print "Routing: Secure Chemical Vault (Zone C)"

    - Else:

      - If item_weight_kg \> 250.0: Print "Routing: Heavy Goods Rack (Zone A)"

      - Else: Print "Routing: Standard Shelving (Zone B)"
