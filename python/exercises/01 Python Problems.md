## Topics Covered in this Exercise:

1.  Basics & Syntax

2.  Variables & Variable Naming

3.  Data Types (int, float, str, bool)

4.  Operators:

    - **Arithmetic Operators:** +, -, \*, /, //, %, \*\*

    - **Comparison Operators:** ==, !=, \>, \<, \>=, \<=

    - **Logical Operators:** and, or, not

    - **Assignment Operators:** =, +=, -=, \*=, /=, //=, %=

# Section 1: Simple Problems (Warm-ups & Core Mechanics)

*Focus: Single-line expression evaluation, direct variable operations, and operator mechanics.*

## Variables, Data Types & Type Conversions

1.  **Store Employee Salary:** Create a variable base_salary = 3200.50. Check and display its data type using the type() function.

2.  **Boolean Type Check:** Assign has_completed_training = True. Verify its data type using type().

3.  **Integer Conversion:** Convert the string "1500" to an integer and multiply it by 2.

4.  **Float Conversion:** Convert an integer sales count 85 to a floating-point number.

5.  **String Representation:** Convert a numeric customer rating 4.8 to a string and combine it with the text " Rating: " using string addition (+).

## Arithmetic & Assignment Operators

6.  **Increment Store Visitors:** Start with visitor_count = 120. Increase it by 1 using the += operator.

7.  **Calculate Total Bill:** An order has an item price of 45.0 and shipping of 5.0. Update item_price directly using += to represent the final bill.

8.  **Apply Inventory Reduction:** You have total_units = 250. A batch of 15 units is sold. Decrease total_units using -=.

9.  **Double Account Credits:** A promotional reward doubles a user's current points balance of 350. Update points using \*=.

10. **Halve Project Duration:** A team completed a project in 40.0 hours. Halve this duration using /=.

11. **Modulus Allocation:** Compute the remainder when 145 customer support tickets are distributed evenly across 6 agents using %.

12. **Integer Division for Crated Goods:** Compute how many full cases of 12 bottles can be packed from 130 total bottles using //.

13. **Exponentiation Power Calculation:** Compute $2^{10}$ representing total possible binary combinations for a 10-bit system using \*\*.

## Comparison & Logical Warm-ups

14. **Check Zero Stock:** Given stock_count = 0, evaluate if the stock is exactly equal to zero using ==.

15. **Target Exceeded Check:** Given quarterly_revenue = 85000 and target = 80000, evaluate if revenue exceeded target using \>.

16. **Verify Non-Negative:** Given account_balance = -15.50, write a comparison statement that evaluates if the balance is non-negative (\>= 0).

17. **Logical AND Inspection:** Evaluate if customer_age = 22 is greater than or equal to 18 AND has_id = True.

18. **Logical OR Inspection:** Check if payment_method = "Card" is equal to "Cash" OR equal to "Card".

19. **Logical NOT Inversion:** Given is_disabled = False, invert its value using the not operator.

# Section 2: Medium Problems (Data Analysis & Multi-Step Logic)

*Focus: Translating business rules and formulas into Python expressions without conditional control flow.*

## Sales & E-Commerce Metrics

20. **Average Revenue Per User (ARPU):** Calculate arpu given total_revenue = 125000.0 and active_users = 2500.

21. **Cart Value Surcharge Calculation:** Given cart_total = 42.50, add a flat handling fee of 3.50 using +=, then evaluate if the updated cart_total is greater than 40.0.

22. **Bulk Discount Threshold Flag:** Create a Boolean expression that checks if quantity_ordered = 75 is greater than or equal to 50 AND customer_type == "Wholesale".

23. **Profitability Condition:** Calculate net_profit = revenue - costs for revenue = 15000 and costs = 12500, then evaluate if net_profit \> 0.

24. **Customer Acquisition Cost (CAC) Ratio:** Calculate cac given marketing_spend = 18000 and new_customers = 450. Evaluate if cac \<= 50.0.

25. **Store Performance Variance:** Calculate the absolute difference between store_a_sales = 4500 and store_b_sales = 5200 using subtraction, then check if store_b_sales != store_a_sales.

## Financial & Operational Data Operations

26. **Compounding Investment Valuation:** Calculate the value of an investment using $A = P \times (1 + r)^{t}$ where P = 10000, r = 0.05, and t = 4.

27. **Compound Balance Update:** Start with balance = 5000.0. Multiply it by 1.08 using \*= to represent 8% annual growth, then add a deposit of 1200.0 using +=.

28. **Debt-to-Income (DTI) Flag:** Given monthly_debt = 1200 and monthly_income = 4000, compute dti_ratio = monthly_debt / monthly_income and check if dti_ratio \< 0.36.

29. **Credit Eligibility Screen:** Evaluate if credit_score = 710 is strictly between 650 and 850 using chained logical comparisons (and).

30. **Operating Margin Percentage:** Compute operating_margin = (operating_income / revenue) \* 100 for operating_income = 32000 and revenue = 128000.

## System & Dataset Metrics

31. **Time Breakdown (Total Seconds to Minutes and Remaining Seconds):** Given total_seconds = 845:

    - Calculate minutes using // 60.

    - Calculate remaining_seconds using % 60.

32. **Capacity Utilization Percentage:** Calculate capacity_used_pct = (current_occupancy / max_capacity) \* 100 for current_occupancy = 412 and max_capacity = 500.

33. **System Alert Condition:** Generate a boolean flag trigger_alert that is True if cpu_usage \> 90.0 OR memory_usage \> 95.0 for cpu_usage = 88.5 and memory_usage = 96.2.

34. **Data Batch Allocator:** Given total_records = 1542 and batch_size = 100:

    - Compute full_batches using //.

    - Compute leftover_records using %.

35. **Sensor Reading Validation Boundary:** Check if a temperature_reading = 104.2 is an outlier (strictly less than 32.0 OR strictly greater than 100.0).

# Section 3: Hard Problems (Multi-Layered Expressions & Complex Business Rules)

*Focus: Expressing complex logic trees, compound mathematical models, and multi-condition evaluations into pure Python assignment and logical statements.*

36. **Complex Fraud Detection Boolean Flag:**

> Evaluate if a transaction is flagged (is_flagged) based on these variables:

- amount = 7500.0

- is_foreign_location = True

- is_known_device = False

- Formula rule: Flagged if amount \> 10000.0 OR (amount \> 5000.0 AND is_foreign_location AND not is_known_device).

37. **Multi-Store Inventory Consolidation:**

    - warehouse_stock = 2500

    - Fulfillment shipment 1 takes 450 units: update warehouse_stock using -=.

    - Fulfillment shipment 2 takes 680 units: update warehouse_stock using -=.

    - Restock delivery adds 1200 units: update warehouse_stock using +=.

    - Check if final warehouse_stock \>= 2000.

38. **Loan Auto-Qualification Matrix:**

> Compute a Boolean flag is_auto_approved given:

- annual_income = 68000

- credit_score = 720

- existing_defaults = 0

- Rule: Approved if (annual_income \>= 60000 AND credit_score \>= 700) AND existing_defaults == 0.

39. **SLA Breach Warning Evaluator:**

> Evaluate if a customer service ticket is marked is_sla_breached given:

- ticket_priority = "High"

- resolution_time_hours = 5.5

- Rule: Breached if (ticket_priority == "High" AND resolution_time_hours \> 4.0) OR (ticket_priority == "Normal" AND resolution_time_hours \> 24.0).

40. **Employee Overtime Gross Pay Formulation:**

> Calculate total pay without using if conditions given:

- regular_hours = 40.0

- overtime_hours = 8.5

- hourly_rate = 28.0

- Overtime rate multiplier = 1.5

- Formulate gross_pay = (regular_hours \* hourly_rate) + (overtime_hours \* hourly_rate \* 1.5).

41. **Net Promoter Score (NPS) Computation:**

> Given promoters = 310, passives = 120, and detractors = 70:

- Calculate total_respondents.

- Calculate pct_promoters = (promoters / total_respondents) \* 100.

- Calculate pct_detractors = (detractors / total_respondents) \* 100.

- Calculate nps_score = pct_promoters - pct_detractors.

42. **Multi-Tiered Discount Qualification Flag:**

> A corporate client gets a premium discount rate if:

- contract_years \>= 3 OR total_annual_volume \>= 100000

- AND is_account_active == True

- AND payment_delinquent == False

> Evaluate for contract_years = 2, total_annual_volume = 125000, is_account_active = True, and payment_delinquent = False.

43. **Data Pipeline Time Breakdown (Hours, Minutes, Seconds):**

> Given total execution time execution_seconds = 12475:

- Compute hours using // 3600.

- Compute remaining_after_hours using % 3600.

- Compute minutes using remaining_after_hours // 60.

- Compute seconds using remaining_after_hours % 60.

44. **Break-Even Quantity Calculation:**

> Given fixed_costs = 45000.0, price_per_unit = 120.0, and variable_cost_per_unit = 70.0:

- Calculate unit_contribution_margin = price_per_unit - variable_cost_per_unit.

- Calculate breakeven_units = fixed_costs / unit_contribution_margin.

45. **Weighted Academic/Assessment Final Score:**

> Calculate a student's final numeric grade based on three weighted components:

- quiz_score = 88.0 (Weight: 20%)

- project_score = 94.0 (Weight: 40%)

- exam_score = 82.0 (Weight: 40%)

- Compute final_score and evaluate if final_score \>= 85.0.

46. **Marketing Campaign Return on Ad Spend (ROAS):**

> Given ad_revenue = 24500.0 and ad_spend = 7000.0:

- Compute roas = ad_revenue / ad_spend.

- Compute roas_percentage = roas \* 100.

- Generate a Boolean flag is_highly_profitable = roas \>= 3.0.

47. **Chained Unit Conversion (Terabytes to Bytes):**

> Given storage capacity tb_storage = 2.5:

- Convert to Gigabytes (gb = tb_storage \* 1024).

- Convert to Megabytes (mb = gb \* 1024).

- Convert to Kilobytes (kb = mb \* 1024).

- Convert to Bytes (bytes_capacity = kb \* 1024).

48. **Inventory Holding Cost Analysis:**

> Given inventory_value = 150000.0, holding_cost_rate = 0.18 (18% annually), and warehouse_space_sqft = 2500:

- Calculate annual_holding_cost = inventory_value \* holding_cost_rate.

- Calculate cost_per_sqft = annual_holding_cost / warehouse_space_sqft.

49. **Price Elasticity of Demand Formulation:**

> Given: Initial Price $P_{1} = 50.0$, New Price $P_{2} = 60.0$
>
> Initial Quantity $Q_{1} = 2000$, New Quantity $Q_{2} = 1500$

- Compute pct_change_quantity = (Q2 - Q1) / Q1

- Compute pct_change_price = (P2 - P1) / P1

- Compute price_elasticity = pct_change_quantity / pct_change_price

50. **Server Health Composite Indicator:**

> A server node status flag is_healthy is determined by:

- cpu_load = 74.2

- memory_load = 81.5

- disk_free_gb = 45.0

- Condition: is_healthy is True if cpu_load \< 80.0 AND memory_load \< 85.0 AND disk_free_gb \>= 20.0.

51. **Simple Interest vs. Compound Interest Growth Gap:**

> Given principal = 8000.0, rate = 0.06, and time_years = 5:

- Calculate simple_interest_total = principal + (principal \* rate \* time_years).

- Calculate compound_interest_total = principal \* ((1 + rate) \*\* time_years).

- Calculate growth_difference = compound_interest_total - simple_interest_total.

52. **Consolidated Multi-Currency Balance Accumulator:**

> Start with total_usd_balance = 0.0.

- Add USD 1200.0 using +=.

- Convert EUR 850.0 to USD (Exchange rate: 1.08) and add to total_usd_balance using +=.

- Convert GBP 400.0 to USD (Exchange rate: 1.27) and add to total_usd_balance using +=.

- Evaluate if total_usd_balance \>= 2500.0.
