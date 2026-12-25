## Section 1: Simple Problems (Warm-ups & Fundamentals)

*Focus: Direct variable assignment, simple arithmetic, basic type inspection, and basic string concatenation.*

**Variables & Data Types**

1.  **Store Student ID:** Create a variable named student_id and assign it the integer value 1042. Print the variable.

2.  **Track Customer Name:** Create a variable named customer_name and assign it "Sarah Smith". Print a message welcoming them using basic string addition (+).

3.  **Item Price:** Store the price of an item (49.99) in a variable called item_price. What data type is this? (Use the type() function to check).

4.  **Subscription Status:** Create a variable is_active and assign it True. Print its type.

5.  **Product SKU:** Store a product SKU code "SKU-9921" in a variable. Convert its type check to a string and print it.

**Basic Calculations for Data Analysis**

6.  **Total Sales Amount:** You sold 5 units of a product. Each unit costs \$15. Store the quantity in quantity and unit price in unit_price. Calculate and print total_sales.

7.  **Monthly Salary to Annual:** Store a monthly salary of 4500 in monthly_salary. Calculate the annual salary and assign it to annual_salary.

8.  **Calculating Profit:** A store bought an item for \$30 (cost_price) and sold it for \$50 (selling_price). Calculate the profit and print it.

9.  **Simple Average:** A store made 100 sales on Monday, 150 on Tuesday, and 200 on Wednesday. Calculate the average_sales over these 3 days.

10. **Calculate Tax:** An item costs \$200 (subtotal). The sales tax rate is 8% (0.08). Calculate the tax_amount and the final_total.

**Strings & Numbers**

11. **Store Location Label:** Store the city "Chicago" in city and state "IL" in state. Combine them into a single variable location formatted as "Chicago, IL" using string concatenation (+).

12. **Repeated Divider:** Store the string "-" in a variable dash. Use multiplication (\*) to print a divider line of 30 dashes.

13. **User Age Conversion:** You received an age input as a string "28". Convert it to an integer using int() and store it in age_int.

14. **Revenue Display:** Create a variable revenue with the float value 1250.50. Convert it to a string and concatenate it with "\$" to display "\$1250.5".

15. **Boolean Comparison:** Store 50 in current_inventory. Check if current_inventory is equal to 0 using the == operator and store the result in is_out_of_stock.

## Section 2: Medium Problems (Multi-Step Logic & Calculations)

*Focus: Converting business formulas into Python code, type casting numeric strings, and handling percentage/fraction calculations.*

**Financial & Sales Calculations**

16. **Discount Calculator:** A product costs \$120 (original_price). A discount of 15% (0.15) is applied. Calculate the discount_amount and the discounted_price.

17. **Calculate Profit Margin:** A company made \$10,000 in revenue (revenue) with \$6,000 in total costs (cost). Calculate the profit_margin_percentage using the formula: $\text{Profit~Margin} = \frac{\text{Revenue} - \text{Cost}}{\text{Revenue}} \times 100$.

18. **Order Total with Shipping:** An online order has 3 items at \$25 each (item_total). Shipping costs \$5.99 (shipping). Tax is 6% applied *only* to the item total. Calculate the grand_total.

19. **Quarterly Revenue Total:** Store the revenue for Q1 (15000.50), Q2 (18200.00), Q3 (16400.75), and Q4 (21000.25). Calculate total_annual_revenue and quarterly_average.

20. **Commission Calculation:** A sales manager earns a base salary of \$3,000 per month. They also earn a 5% commission on their monthly sales volume of \$45,000. Calculate their total income for the month.

**E-Commerce & Customer Metrics**

21. **Average Order Value (AOV):** A website made \$45,000 in total revenue (total_revenue) from 600 orders (total_orders). Calculate the average_order_value.

22. **Units Per Transaction (UPT):** A store sold a total of 1,200 items across 300 customer transactions. Calculate the upt.

23. **Conversion Rate:** A landing page received 2,500 visitors (total_visitors) and 125 of them bought a product (conversions). Calculate the conversion_rate_percentage ($\frac{\text{Conversions}}{\text{Visitors}} \times 100$).

24. **Customer Acquisition Cost (CAC):** A marketing campaign cost \$5,000 (marketing_spend) and acquired 200 new customers (new_customers). Calculate the cac.

25. **Churn Rate:** At the start of the month, a service had 1,000 subscribers (start_subscribers). During the month, 40 subscribers canceled (churned_subscribers). Calculate the churn_rate_percentage.

**Unit & Data Conversions**

26. **Minutes to Hours:** A customer support representative worked 345 minutes on calls (total_minutes). Calculate the total hours as a floating-point number (hours_float) and as whole hours (whole_hours) using integer division //.

27. **Remaining Seconds:** Convert 500 seconds into whole minutes and remaining seconds using integer division // and the modulus operator %.

28. **Celsius to Fahrenheit:** Convert a temperature reading of 22.5 degrees Celsius to Fahrenheit using the formula: $F = \left( C \times \frac{9}{5} \right) + 32$.

29. **Kilobytes to Bytes:** A dataset file size is 4.5 Megabytes (mb). Convert this size to Bytes ($1\text{~MB} = 1024\text{~KB}$, $1\text{~KB} = 1024\text{~Bytes}$).

30. **Currency Conversion:** Convert \$250 USD to EUR assuming an exchange rate of 0.92 EUR per 1 USD.

**Type Handling & Formatting Workarounds**

31. **Extracting Digits with Modulus:** You have a 4-digit transaction ID stored as an integer 8492. Find the last digit using the modulus operator % 10.

32. **Combining Metrics into a Report Line:** Given metric_name = "Revenue" and value = 5000, construct and print the string "Metric: Revenue \| Value: 5000" without using f-strings or string formatting methods (use str() and +).

33. **Swapping Variable Values:** You accidentally swapped two data columns. Variable col1 holds "Price" and col2 holds "Quantity". Swap their values so col1 holds "Quantity" and col2 holds "Price".

34. **Weighted Average Score:** A student's exam score is 85 (weight 60%) and project score is 92 (weight 40%). Calculate the final_weighted_score.

35. **Growth Calculation:** Last year's active users were 8,000 (previous_users). This year's active users are 10,400 (current_users). Calculate the percentage growth rate.

## Section 3: Hard Problems (Business Logic, Mathematical Edge Cases & Multi-Step Workflows)

*Focus: Complex data transformations using basic arithmetic operators, manual rounding using math logic/type casting, and multi-variable business formulas.*

36. **Manual Rounding to 2 Decimal Places:** You have a calculated percentage 15.6789123. Without using string formatting or specialized library functions, multiply it by 100, cast it to an integer int(), and divide by 100 to truncate it to 2 decimal places.

37. **Compound Interest Calculation:** An investment of \$5,000 (principal) grows at an annual interest rate of 6% (0.06) compounded annually for 3 years (years). Calculate the final amount using the compound interest formula: $A = P \times (1 + r)^{t}$.

38. **Customer Lifetime Value (LTV):** Calculate a customer's LTV given:

    - avg_purchase_value = 75.0

    - purchase_frequency_per_year = 4.0

    - average_customer_lifespan_years = 3.5

    - Formula: $\text{LTV} = \text{Average~Purchase~Value} \times \text{Purchase~Frequency} \times \text{Lifespan}$.

39. **Inventory Warehousing Calculation:** A warehouse has 1,375 items. Each shipping crate holds 48 items. Calculate:

    1.  How many full crates can be filled? (Use //)

    2.  How many items will be left over without a full crate? (Use %)

40. **Bulk Discount Threshold Logic:** A wholesaler offers a tier where if you buy 100 or more items, price per unit drops from \$10 to \$8. Create variables quantity_bought = 120 and is_eligible_for_discount = quantity_bought \>= 100. Compute total cost dynamically assuming eligibility is true.

41. **Time Breakdown for Data Processing:** An automated data pipeline script takes 7,384 seconds to run. Convert this total time into hours, minutes, and remaining seconds.

    - *Hint:* Use // and %.

42. **Net Net Sales (Returns and Allowances):**

    - gross_sales = 50000.0

    - returns = 2300.0

    - discounts = 1500.0

    - allowances = 800.0

Calculate net_sales and print the ratio of returns to gross sales as a percentage.

43. **Simple Linear Trend Projection:** You fit a basic line to sales data: $y = mx + b$.

    - Slope $m = 150.5$ (growth per month)

    - Intercept $b = 2000$ (starting sales)

    - Calculate the projected sales for month $x = 12$.

44. **Splitting a Restaurant Bill with Tip:** A team dinner bill is \$340.50. You want to add a 18% tip on the subtotal. Then split the total bill evenly among 6 team members. Calculate how much each person owes.

45. **Adjusted Present Value (PV):** Calculate the present value of receiving \$10,000 in 5 years assuming a discount rate of 5% (0.05).

    - Formula: $PV = \frac{\text{Future~Value}}{(1 + r)^{n}}$

46. **Data Storage Cost Calculator:** A cloud provider charges \$0.023 per GB per month for standard storage. You store 3.5 Terabytes ($1\text{~TB} = 1024\text{~GB}$) of raw data for a year (12 months). Calculate the annual storage cost.

47. **Calculating Net Promoter Score (NPS) Component Ratios:** Out of 500 survey responses:

    - promoters = 280

    - passives = 140

    - detractors = 80

Calculate pct_promoters and pct_detractors, then subtract pct_detractors from pct_promoters to get the final nps_score.

48. **Formatting Large Numbers Manually (Without String Tools):** Given a total sales figure of 1500000 (1.5 million), create two variables: millions (total_sales / 1000000) and print a statement like "Total Sales: 1.5 Millions" by converting numbers to strings and joining with +.

49. **Price Elasticity of Demand (Basic):**

    - Initial Price $P_{1} = 20$, New Price $P_{2} = 25$

    - Initial Quantity $Q_{1} = 1000$, New Quantity $Q_{2} = 800$

    - Calculate percentage change in quantity: $\frac{Q_{2} - Q_{1}}{Q_{1}}$

    - Calculate percentage change in price: $\frac{P_{2} - P_{1}}{P_{1}}$

    - Calculate Elasticity: $\frac{\text{\%~Change~in~Quantity}}{\text{\%~Change~in~Price}}$

50. **Determining Overtime Pay:** An employee works 48 hours in a week.

    - regular_hours = 40

    - overtime_hours = 8

    - hourly_rate = 25.0

    - Overtime rate is $1.5 \times$ hourly_rate.

Calculate regular_pay, overtime_pay, and total_gross_pay.

51. **Calculating Break-Even Point in Units:**

    - fixed_costs = 25000.0 (rent, salaries)

    - price_per_unit = 50.0

    - variable_cost_per_unit = 30.0

Calculate the break-even quantity using formula: $\text{Break-Even~Units} = \frac{\text{Fixed~Costs}}{\text{Price~Per~Unit} - \text{Variable~Cost~Per~Unit}}$.

52. **Simple Ratio Analysis (Debt-to-Equity):** A business has total liabilities of \$150,000 and total equity of \$300,000.

    1.  Calculate the debt_to_equity_ratio.

    2.  Convert the ratio into a formatted summary string: "Debt to Equity Ratio: 0.5" using standard type casting (str()) and addition (+).
