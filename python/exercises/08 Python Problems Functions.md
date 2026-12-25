# Practice Exercises: Python Functions 

## Topics Covered in this Exercise:

1.  Introduction to Functions (Purpose & Reusability)

2.  Basic Function Definition (def) and Invocation (Calling)

3.  Built-In Functions (print(), len(), type(), sum()) vs. User-Defined Functions

4.  Parameters vs. Arguments

5.  Single and Multiple Parameters

6.  Positional Arguments vs. Keyword Arguments

7.  Default Parameter Values

8.  Variable-Length Arguments (\*args and \*\*kwargs)

9.  Print Output vs. Return Values (return)

10. Functions Combined with Loops, Strings, Lists, Tuples, Dictionaries, and Sets

11. Cumulative Coverage: Basics, Variables, Data Types, Strings, Lists, Tuples, Dictionaries, Sets, Loops, and Functions

# Section 1: Simple Problems (Warm-ups & Core Syntax)

*Focus: Basic function definition, parameter passing, positional vs. keyword arguments, and default values.*

## Basic Definition & Calling

1.  **Hello World Function:** Define a function named say_hello() that prints "Welcome to Data Analytics Training!". Call the function.

2.  **Built-In vs Custom Identification:** Write a short comment explaining the difference between built-in functions (like len()) and user-defined functions created with def.

3.  **Simple Greeting with Parameter:** Define a function greet_user(name) that takes a single string parameter and prints "Hello, \[name\]! Let's analyze some data.". Call it with "Zahoor".

4.  **Rectangle Area Calculator:** Define a function calculate_area(length, width) that takes two parameters, multiplies them, and prints the result. Call it using positional arguments 10 and 5.

5.  **Keyword Arguments:** Using the calculate_area(length, width) function from problem 4, call it using explicit keyword arguments: width=8, length=12.

6.  **Default Parameter Value:** Define a function apply_tax(subtotal, tax_rate=0.05) where tax_rate defaults to 0.05. Calculate and print subtotal + (subtotal \* tax_rate). Call it once with only subtotal = 200.0, and once with subtotal = 500.0 and tax_rate = 0.08.

7.  **Multiple Defaults:** Define a function setup_connection(host="localhost", port=5432, timeout=30) that prints all three configuration values. Call it using different combinations of default overrides.

## Return vs. Print

8.  **Print vs. Return Demonstration:** Define a function add_numbers_print(a, b) that prints a + b. Define another function add_numbers_return(a, b) that returns a + b. Assign both to variables and print their variable types to prove that printed functions return None.

9.  **Basic Return Value:** Define a function square_number(num) that returns the square of num (num \*\* 2). Assign the return value of square_number(9) to a variable result and print it.

10. **Temperature Conversion Function:** Define a function celsius_to_fahrenheit(celsius) that calculates and returns Fahrenheit using the formula (celsius \* 9/5) + 32. Call it for 25.0 degrees Celsius.

11. **Boolean Return Function:** Define a function is_even(number) that returns True if number % 2 == 0, else False. Test it with 14 and 17.

12. **String Formatting Return:** Define a function format_full_name(first, last) that returns a capitalized full name string formatted as "Last, First".

## Variable-Length Arguments (\*args and \*\*kwargs)

13. **Summing Arbitrary Numbers (**\*args**):** Define a function calculate_total(\*args) that uses a for loop to sum all numbers passed into \*args and returns the total. Test it with (10, 20, 30, 40).

14. **Finding Maximum Value (**\*args**):** Define a function find_maximum(\*args) that accepts any number of numeric arguments and returns the highest value using a loop (without using max()).

15. **User Profile Printer (**\*\*kwargs**):** Define a function print_user_profile(\*\*kwargs) that iterates over .items() of kwargs and prints each detail as "\[Key\]: \[Value\]". Test it with name, role, and city keywords.

16. **Configuration Builder (**\*\*kwargs**):** Define a function create_config(\*\*kwargs) that returns the dictionary of keyword arguments passed to it. Call it with database settings.

17. **Combining Positional and** \*args**:** Define a function log_event(level, \*messages) where level is a mandatory string and \*messages collects multiple log strings. Print them together.

18. **Comprehensive Parameter Signature:** Define a function complex_processor(mode, \*args, active=True, \*\*kwargs) that prints all parameters to demonstrate parameter order rules in Python.

# Section 2: Medium Problems (Collections, Loops & Data Processing)

*Focus: Writing reusable functions that manipulate lists, tuples, dictionaries, and utilize loops internally.*

## Functions with Lists and Tuples

19. **List Summation Helper:** Define a function sum_list(numbers) that takes a list of numbers, iterates through it using a for loop, and returns the total sum.

20. **List Filtering Function:** Define a function filter_positive(numbers) that takes a list of integers and returns a new list containing only numbers greater than 0.

21. **Tuple Statistics Function:** Define a function get_min_max(data_tuple) that accepts a tuple of numbers and returns a tuple (min_val, max_val) using built-ins or loop logic.

22. **List Deduplication Function:** Define a function remove_duplicates(input_list) that takes a list with duplicate elements, removes duplicates using a loop and an accumulator list (or set conversion), and returns the clean list.

23. **String List Sanitizer:** Define a function clean_strings(string_list) that takes a list of messy strings, strips whitespace, converts them to lowercase, and returns the cleaned list.

## Functions with Dictionaries and Sets

24. **Dictionary Value Totalizer:** Define a function calculate_cart_total(cart_dict) that takes a dictionary of item prices ({"item1": 20.0, "item2": 15.0}) and returns the total cost sum.

25. **Key Existence Checker:** Define a function check_permission(permissions_dict, target_key) that returns True if target_key is in permissions_dict, else False.

26. **Inverted Dictionary Builder:** Define a function invert_mapping(mapping_dict) that takes a dictionary and returns a new dictionary where keys and values are swapped.

27. **Set Intersection Finder:** Define a function find_common_skills(set_a, set_b) that returns the intersection of two skill sets.

28. **Word Frequency Counter:** Define a function count_words(sentence) that splits a sentence into words and returns a dictionary counting each word's frequency.

## Algorithmic & Control Flow Functions

29. **Factorial Function (Loop-Based):** Define a function compute_factorial(n) that calculates and returns $n!$ using a for or while loop.

30. **Prime Number Validator:** Define a function is_prime(n) that returns True if integer n is prime, and False otherwise.

31. **Fibonacci Sequence Generator Function:** Define a function generate_fibonacci(limit) that returns a list containing the first limit numbers of the Fibonacci sequence.

32. **Custom Search Function:** Define a function search_item(collection, target) that iterates through a list or tuple and returns the index position of target, or -1 if not found.

33. **Moving Average Calculator:** Define a function calculate_moving_average(data_list, window_size) that computes and returns a list of moving averages.

34. **Nested List Flattening Function:** Define a function flatten_2d_list(matrix) that takes a 2D list and returns a single 1D flat list using nested loops.

35. **Conditional Data Aggregator:** Define a function summarize_transactions(transactions_list) that iterates through a list of tuples \[("DEP", 100), ("WITH", 50), ("DEP", 200)\] and returns the final net balance.

# Section 3: Hard Problems (Advanced Pipelines & Multi-Domain Integration)

*Focus: Complex data processing functions, multi-tier data transformation, and robust modular architectures.*

36. **Sales Data Analytics Summary Function:**

    - Define a function analyze_sales(sales_records) where sales_records is a list of dictionaries:\[{"item": "Laptop", "price": 1000, "qty": 2}, {"item": "Mouse", "price": 25, "qty": 10}\]

    - The function should calculate and return a summary dictionary containing: total_revenue, total_items_sold, and highest_priced_item.

37. **Dynamic Query Clause Builder (**\*args **&** \*\*kwargs**):**

    - Define a function build_sql_query(table_name, \*columns, \*\*filters):

      - table_name is a string (e.g., "users").

      - \*columns represents column names to select (default to \* if empty).

      - \*\*filters represents WHERE conditions (id=1, status="active").

    - Return a formatted SQL query string.

38. **Config Merger Utility Function:**

    - Define a function merge_configurations(default_config, \*override_configs, \*\*custom_settings):

      - Start with a copy of default_config.

      - Sequentially update it with any dictionaries passed in \*override_configs.

      - Finally, update it with keyword arguments from \*\*custom_settings.

    - Return the final merged dictionary.

39. **Student Grade Report Formatter:**

    - Define a function generate_report_card(student_name, \*exam_scores, \*\*metadata):

      - Calculate the average of exam_scores.

      - Determine a letter grade (A if $\geq 90$, B if $\geq 75$, C if $\geq 60$, else F).

      - Combine student_name, average score, letter grade, and any metadata dictionary entries into a single formatted result dictionary. Return it.

40. **Data Cleaning Pipeline Function:**

    - Define a function clean_dataset(dataset_list, remove_nulls=True, uppercase_strings=True):

      - Iterate through a list of mixed data entries or strings.

      - Apply whitespace stripping, conditional uppercasing, and filtering out empty/null entries based on parameters. Return the cleaned list.

41. **Matrix Transpose Function:**

    - Define a function transpose_matrix(matrix) that takes a 2D list (matrix) and returns its transposed 2D list using nested loops.

42. **Group-By Aggregator Function:**

    - Define a function group_by_category(items_list) where items_list is a list of dictionaries with "category" and "price" keys.

    - Return a dictionary grouping item prices into lists by category: {"Tech": \[1000, 500\], "Apparel": \[40, 60\]}.

43. **Simulated Authentication & Role Gatekeeper:**

    - Define a function authorize_user(username, password, session_db, required_role="Viewer"):

      - Check if username exists in session_db dictionary and if password and role match. Return True or False.

44. **Running Total Accumulator Function:**

    - Define a function compute_running_totals(numbers_list) that takes a list of numbers and returns a new list where each element is the cumulative sum up to that index.

45. **Frequency Distribution & Percentage Calculator:**

    - Define a function calculate_frequency_distribution(data_collection):

      - Count occurrences of each item in a list or tuple.

      - Calculate the percentage share of each item relative to total items.

      - Return a dictionary mapping each item to its calculated percentage share.

46. **Nested Dictionary Search Helper:**

    - Define a function deep_search(nested_dict, target_key):

      - Recursively or iteratively search through a multi-level nested dictionary for target_key. Return its value if found, or "Not Found" if missing.

47. **Custom Sorting Key Generator Function:**

    - Define a function sort_employees_by_salary(employee_list) where employees are dictionaries with "name" and "salary". Use a custom sorting function/lambda or loop mechanism to return employees sorted in descending order by salary.

48. **Simulated Pagination Function:**

    - Define a function paginate_records(records_list, page_number=1, page_size=10):

      - Calculate slice indices based on page_number and page_size. Return the subset slice of records for that page.

49. **Outlier Detection Function (Z-Score Simplified):**

    - Define a function detect_outliers(numeric_list, threshold=2.0):

      - Calculate the mean and approximate deviation of numeric_list.

      - Identify and return a list of values that deviate significantly (outliers).

50. **Consolidated Log Parser Function:**

    - Define a function parse_server_logs(logs_list, severity_filter="ERROR"):

      - Iterate through a list of log strings. Filter and return only logs matching the specified severity_filter.

51. **Compound Interest Projection Function:**

    - Define a function project_investment(principal, annual_rate, years):

      - Calculate year-by-year compound growth using a loop and return a list of ending balances for each year.

52. **Master Data Pipeline Coordinator:**

    - Define a master function run_data_pipeline(raw_data, transform_func, filter_func):

      - Take a raw list of data, apply a transformation function, apply a filtering function, and return the final processed dataset ready for analysis.
