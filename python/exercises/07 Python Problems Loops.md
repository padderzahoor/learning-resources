# Practice Exercises: Python Loops & Iteration Control

## Topics Covered in this Exercise:

1.  Python Syntax Basics & Variables

2.  Primitive & Collection Data Types (int, float, str, bool, list, tuple, dict, set)

3.  for Loops & Iteration Over Sequences

4.  while Loops & Condition-Driven Iteration

5.  range() Generator Usage (range(stop), range(start, stop), range(start, stop, step))

6.  Loop Control Statements (break, continue, pass)

7.  Loop else Clauses

8.  Infinite Loops & Accumulator Patterns

9.  Nested Loops & Multi-Dimensional Processing

# Section 1: Simple Problems (Warm-ups & Core Mechanics)

*Focus: Direct loop syntax, range-based counting, basic list iteration, and control keywords.*

## Range Generator & Counting Loops

1.  **Count Up 1 to 10:** Write a for loop using range(1, 11) to print numbers from 1 to 10 on separate lines.

2.  **Even Numbers Range:** Use range(2, 21, 2) inside a for loop to print all even numbers between 2 and 20 (inclusive).

3.  **Countdown Sequence:** Write a for loop using range(10, 0, -1) to print a countdown from 10 down to 1, followed by printing "Blastoff!" after the loop.

4.  **Basic Accumulator Sum:** Initialize total_sum = 0. Use a for loop with range(1, 101) to sum integers from 1 to 100. Print total_sum.

5.  **Basic While Counter:** Initialize counter = 1. Use a while loop to print counter while it is less than or equal to 5, incrementing counter by 1 on each iteration.

## Iterating Over Collections

6.  **List Element Printing:** Given cities = \["Delhi", "Mumbai", "Srinagar", "Bangalore"\], iterate over the list using a for loop and print each city name.

7.  **Character Iteration:** Given word = "Python", use a for loop to print every character of the string on a new line.

8.  **Tuple Value Accumulation:** Given prices = (12.50, 45.00, 9.99, 100.00), iterate through the tuple with a for loop to calculate the total sum. Print total_sum.

9.  **Set Deduplicated Inspection:** Given unique_tags = {"data", "sql", "python", "analytics"}, write a for loop to iterate through and print each tag.

10. **Dictionary Key Iteration:** Given employee = {"name": "Zahoor", "role": "Analyst", "salary": 65000}, iterate over employee.keys() and print each key.

11. **Dictionary Unpacking Iteration:** Using the same employee dictionary, use for key, value in employee.items(): to print each key-value pair formatted as "key: value".

## Control Keywords (break, continue, pass)

12. **Early Loop Exit (**break**):** Iterate through numbers = \[10, 20, 30, 999, 40, 50\]. If a number equals 999, terminate the loop immediately using break. Print each processed number.

13. **Skip Iteration (**continue**):** Write a for loop over range(1, 11). Use continue to skip printing odd numbers, so only even numbers are printed.

14. **Placeholder Execution (**pass**):** Iterate through items = \["item1", "item2", "item3"\]. If item == "item2", use the pass statement as a placeholder, otherwise print the item.

15. **Conditional While Break:** Initialize val = 10. Write a while True: loop (infinite structure) that decrements val by 1 and breaks out when val == 0.

# Section 2: Medium Problems (Structured Data Processing & Multilevel Logic)

*Focus: Data cleaning routines, string parsing loops, dictionary transformations, and nested loops.*

## Algorithmic Iteration & Filtering

16. **Filter Even and Odd into Separate Lists:** Given raw_numbers = \[12, 7, 23, 42, 18, 29, 30\], write a for loop that appends even numbers to evens = \[\] and odd numbers to odds = \[\].

17. **Custom String Vowel Counter:** Prompt the user for a text string or use text = "Data Science". Convert it to lowercase and use a for loop with conditional checks to count the total number of vowels (a, e, i, o, u).

18. **Find Maximum Without** max()**:** Given scores = \[78, 92, 45, 88, 99, 63\], initialize highest = scores\[0\]. Iterate through the list using a for loop to find and print the highest score manually.

19. **Factorial Calculation:** Calculate the factorial of n = 6 ($6! = 6 \times 5 \times 4 \times 3 \times 2 \times 1$) using a while loop or for loop. Print the final result.

20. **String Sanitization Loop:** Given dirty_strings = \[" sales ", "PRODUCT ", " inventory "\], write a for loop that strips whitespace, converts strings to lowercase, and appends clean values to clean_strings = \[\].

## Data Parsing & Index-Based Loops

21. **Enumerated Element Printing (**enumerate()**):** Given tasks = \["email", "analysis", "reporting", "review"\], use for idx, task in enumerate(tasks, start=1): to print "1. email", "2. analysis", etc.

22. **Parallel List Iteration (**zip()**):** Given products = \["Laptop", "Mouse", "Keyboard"\] and prices = \[800, 25, 45\], use for prod, price in zip(products, prices): to print "Laptop costs \$800".

23. **Finding Specific Substring Indices:** Given logs = \["INFO: Start", "ERROR: Db failed", "WARN: Low Memory", "ERROR: Auth timeout"\], write a loop to search for entries containing "ERROR" and append their list indices to error_indices = \[\].

24. **Reverse Iteration Without Methods:** Given letters = \["a", "b", "c", "d", "e"\], write a for loop using range(len(letters) - 1, -1, -1) to print elements in reverse order without using .reverse() or \[::-1\].

25. **Dictionary Filtering:** Given stock_levels = {"laptops": 12, "desktops": 0, "monitors": 5, "keyboards": 0}, write a loop using .items() to create a list out_of_stock = \[\] containing keys where quantity is 0.

## Nested Loop Basics

26. **Multiplication Table (1 to 5):** Use nested for loops where outer loop i ranges from 1 to 5 and inner loop j ranges from 1 to 5 to print a grid of multiplication products.

27. **Pattern Generation (Right-Angled Triangle):** Write a nested loop structure to print the following asterisk pattern up to n = 5 rows:

> \*
>
> \*\*
>
> \*\*\*
>
> \*\*\*\*
>
> \*\*\*\*\*

28. **Flattening a 2D List:** Given matrix = \[\[1, 2, 3\], \[4, 5, 6\], \[7, 8, 9\]\], use nested for loops to append every number into a single flat list flattened = \[\].

29. **Sub-item Sums in Nested List:** Given quarterly_sales = \[\[1000, 1500\], \[2000, 2200\], \[1800, 1900\]\], use a loop to iterate over each sublist, calculate the sum of each sublist, and print "Quarter X Total: Y".

30. **Loop** else **Clause Demonstration:** Iterate through numbers = \[2, 4, 6, 8, 10\]. Check if any number is odd. If an odd number is found, break. Use the for...else block to print "All numbers are even" if no break was triggered.

# Section 3: Hard Problems (Business Logic, Mathematical Trees & Pipelines)

*Focus: State accumulation, nested data parsing, multi-variable tracking, and optimization routines.*

31. **Fibonacci Sequence Generator:** Generate the first 15 numbers of the Fibonacci sequence ($0,1,1,2,3,5,8,13,\ldots$) using a for or while loop, storing results in fib_sequence = \[\].

32. **Prime Number Identification:** Prompt for an integer num = 29. Use a for loop over range(2, num) with a flag variable or for...else construct to test if num is a prime number.

33. **Prime Numbers Range Search:** Write a nested loop structure to find and collect all prime numbers between 2 and 50 into a list primes = \[\].

34. **Nested Dictionary Data Mining:** Given the structure:

> sales_data = {
>
> "Store_A": {"laptops": 15, "phones": 30, "monitors": 10},
>
> "Store_B": {"laptops": 20, "phones": 12, "monitors": 25},
>
> "Store_C": {"laptops": 8, "phones": 45, "monitors": 18}
>
> }
>
> Use nested loops to calculate and print the grand total number of "laptops" sold across all stores.

35. **Customer Churn State Machine:** Given a list of customer account activity statuses: activity_logs = \["active", "active", "warning", "active", "inactive", "active"\] Iterate through the list. Maintain a count of "active" events. If "inactive" is encountered, increment churn_count. Stop processing if churn_count == 2 using break.

36. **Removing Duplicates While Preserving Order:** Given duplicate_list = \["apple", "banana", "apple", "cherry", "banana", "date"\], use a loop and an accumulator list unique_list = \[\] to remove duplicate items while retaining original order (without using set()).

37. **Simulating Interactive Login Retry System:** Initialize correct_pin = "5432", attempts = 0, and max_attempts = 3. Write a while loop simulating pin entry checks:

    - Mock input attempts inside the loop or re-assign a test variable.

    - If pin matches, print "Access Granted" and break.

    - Increment attempts. If attempts == max_attempts, print "Account Locked" and terminate.

38. **Continuous Inventory Depletion Tracker:**

    - Start with warehouse_stock = 150.

    - Given a sequence of order demands: orders = \[30, 45, 50, 40, 20\].

    - Iterate through orders. Deduct each order from warehouse_stock.

    - If an order exceeds remaining stock, print "Order of X units cannot be fulfilled (Only Y left)" and skip it using continue or break out.

39. **Transposing a 2D Matrix via Nested Loops:** Given a $3 \times 2$ matrix:original_matrix = \[\[1, 2\], \[3, 4\], \[5, 6\]\] Use nested loops to construct its $2 \times 3$ transpose:transposed_matrix = \[\[1, 3, 5\], \[2, 4, 6\]\]

40. **Pairwise Combination Search:** Given a list of transaction values amounts = \[10, 25, 30, 45, 50\], use nested loops to find all distinct pairs of numbers that add up to a target sum of 75. Append these pairs as tuples to matching_pairs = \[\].

41. **Consecutive Duplicate Counter:** Given a string data_stream = "AAABBBCCDAAA", use a loop to compress consecutive repeated characters into counts (e.g., "3A3B2C1D3A").

42. **Nested Dictionary Category Summarizer:** Given a list of item dictionaries:

> inventory = \[
>
> {"name": "Laptop", "cat": "Tech", "price": 1000},
>
> {"name": "Shirt", "cat": "Apparel", "price": 40},
>
> {"name": "Phone", "cat": "Tech", "price": 500},
>
> {"name": "Jeans", "cat": "Apparel", "price": 60}
>
> \]
>
> Iterate over the list to calculate the total price sum per category, storing the result in a new dictionary category_totals = {}.

43. **Simulating Batch Processing with Remainder Handling:** Given records = list(range(1, 28)) (27 records) and batch_size = 5. Write a loop that processes records in slices of 5 using range(0, len(records), batch_size) and prints "Processing Batch: \[slice\]".

44. **Counting Frequency of Words in Text:** Given a raw sentence sentence = "data science is awesome and data analysis is fun".

    - Convert string to lowercase and split into words using .split().

    - Iterate over the words list using a loop to build a frequency dictionary word_counts = {}.

45. **Nested Loop Character Grid Alignment:** Write nested loops to generate a $5 \times 5$ grid of coordinates printed as strings:

> (0,0) (0,1) (0,2) (0,3) (0,4)
>
> (1,0) (1,1) (1,2) (1,3) (1,4)
>
> ...
>
> (4,0) (4,1) (4,2) (4,3) (4,4)

46. **Bubbling Largest Element to End (Bubble Pass):** Given numbers = \[45, 12, 89, 33, 67\], write a single for loop over indices range(len(numbers) - 1) that compares adjacent elements (numbers\[i\] and numbers\[i+1\]) and swaps them if numbers\[i\] \> numbers\[i+1\]. Print the list after one complete pass.

47. **Calculating Moving Average (Window Size 3):** Given time-series metrics data = \[10, 20, 30, 40, 50, 60\], write a loop using slicing or index arithmetic to compute a 3-period moving average for each valid window, storing values in moving_averages = \[\].

48. **Nested List Filter and Flatten Pipeline:** Given a list containing mixed nested elements and empty sublists:nested_records = \[\[12, 15\], \[\], \[18, 22, 25\], \[\], \[30\]\] Iterate through outer and inner lists. Skip empty sublists, keep only values greater than 15, and store them in filtered_flat = \[\].

49. **Building a Inverted Dictionary Lookup:** Given user_roles = {"Alice": "Admin", "Bob": "Viewer", "Charlie": "Admin", "David": "Editor"}. Iterate through user_roles.items() to construct an inverted dictionary mapping each role to a list of user names:role_to_users = {"Admin": \["Alice", "Charlie"\], "Viewer": \["Bob"\], "Editor": \["David"\]}.

50. **Searching Cross-Referenced Datasets:** Given two lists of IDs:db_users = \[101, 102, 103, 104, 105\]active_session_users = \[102, 105, 108\] Write a loop to identify which db_users are currently inactive (not in active_session_users) without using set difference operators. Store them in inactive_users = \[\].

51. **Safe Running Division Accumulator:** Given a series of dividend-divisor pairs:pairs = \[(100, 2), (50, 0), (80, 4), (0, 10), (60, 0)\] Iterate through pairs. If the divisor is 0, print "Warning: Division by zero skipped" using continue. Otherwise, calculate division and append to results = \[\].

52. **Simulating Bank Balance Account Consolidation:**

    - Start with account_balance = 1000.0.

    - Given ledger transactions: ledger = \[("DEP", 200), ("WITH", 150), ("WITH", 1200), ("DEP", 500), ("WITH", 100)\].

    - Loop through ledger.

    - If transaction is "DEP", add to balance.

    - If transaction is "WITH", check if account_balance \>= amount. If True, subtract amount. Else, print "Overdraft prevented for amount: X" and skip transaction.

    - Print final account_balance.
