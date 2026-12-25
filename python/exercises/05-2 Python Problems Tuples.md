# Practice Exercises: Python Tuples

## Topics Covered in this Exercise:

1.  Creating Tuples (Empty, Single-element, Multi-element, Packed, and Mixed Types)

2.  Tuple Indexing (Positive & Negative Indexing)

3.  Tuple Slicing (\[start:stop:step\])

4.  Tuple Immutability Rules & Behaviors

5.  Tuple Methods (count(), index())

6.  Sequence Operations & Built-ins (+, \*, len(), in, not in)

7.  Tuple Unpacking & Nested Tuple Navigation

# Section 1: Simple Problems (Warm-ups & Core Operations)

*Focus: Direct syntax execution, fundamental indexing, slicing, and built-in tuple methods.*

## Creation & Direct Indexing

1.  **Empty Tuple Initialization:** Create an empty tuple named empty_tuple using parentheses () and another named empty_tuple2 using the tuple() constructor function. Print the type of both.

2.  **Single-Element Tuple Gotcha:** Create two variables: val1 = ("Data Analytics") and val2 = ("Data Analytics",). Print type(val1) and type(val2) to demonstrate the requirement of the trailing comma.

3.  **Multi-Type Tuple Storage:** Create a tuple named user_record containing the following items in order:

    - "Sameer" (str)

    - 104 (int)

    - 98.5 (float)

    - True (bool)

> Print user_record and its total item count using len().

4.  **First & Last Element Lookup:** Given daily_temperatures = (22.5, 24.0, 19.8, 25.1, 21.3), print the first element using positive indexing \[0\] and the last element using negative indexing \[-1\].

5.  **Middle Item Access:** Given cities = ("Delhi", "Mumbai", "Srinagar", "Bangalore", "Kolkata"), access and print the third item ("Srinagar") using indexing.

## Slicing & Sequence Mechanics

6.  **Extract First Three Elements:** Given months = ("Jan", "Feb", "Mar", "Apr", "May", "Jun"), extract and print the first 3 months (("Jan", "Feb", "Mar")) using slicing.

7.  **Extract Last Two Elements:** Given status_codes = (200, 201, 301, 404, 500), extract the last two codes ((404, 500)) using negative slicing.

8.  **Step Slicing (Even Positions):** Given digits = (0, 1, 2, 3, 4, 5, 6, 7, 8, 9), extract all elements at even index positions ((0, 2, 4, 6, 8)) using a step slice \[::2\].

9.  **Reverse Tuple via Slicing:** Given letters = ("a", "b", "c", "d"), reverse the tuple using a negative step slice \[::-1\] and store it in reversed_letters.

10. **Tuple Concatenation:** Combine quarter1 = ("Jan", "Feb", "Mar") and quarter2 = ("Apr", "May", "Jun") into a new tuple first_half using the + operator.

11. **Tuple Repetition:** Create a single-element tuple divider = ("-",) and multiply it by 15 using \* to generate a tuple with 15 dashes.

12. **Membership Verification (**in**):** Given roles = ("admin", "editor", "viewer"), evaluate if "editor" exists in roles using the in operator and print the Boolean result.

## Built-in Methods (count() & index())

13. **Count Frequency:** Given responses = ("Yes", "No", "Yes", "Yes", "No", "Maybe", "Yes"), use .count() to calculate and print how many times "Yes" appears.

14. **Find Item Index:** Given product_skus = ("SKU-10", "SKU-20", "SKU-30", "SKU-40"), find and print the index position of "SKU-30" using .index().

15. **Index Range Search:** Given scores = (10, 20, 30, 20, 40, 20, 50), find the index of the number 20 starting search *after* index position 2 using .index(20, 2).

# Section 2: Medium Problems (Structural Logic & Immutability Rules)

*Focus: Immutability workarounds, tuple conversion pipelines, tuple unpacking, and nested tuple access.*

## Immutability Mechanics & Sequence Conversions

16. **Tuple Immutability Rule:** Given coordinates = (12.97, 77.59), write a comment explaining why direct assignment like coordinates\[0\] = 13.00 raises a TypeError in Python.

17. **Updating a Tuple via List Conversion:** Given original_tuple = ("Python", "SQL", "Excel"):

    - Convert original_tuple to a list using list().

    - Append "Power BI" to the list.

    - Convert the list back to a tuple named updated_tuple.

    - Print updated_tuple.

18. **Deleting an Item via Conversion:** Given item_codes = (101, 999, 102, 103):

    - Convert item_codes to a list.

    - Remove the invalid item 999.

    - Convert it back to a tuple and print it.

19. **Complete Tuple Re-assignment:** Given config = ("v1.0", "active"), concatenate ("dark_theme",) to config using config = config + ("dark_theme",). Print config and explain why this re-assignment is valid while item modification is not.

## Tuple Unpacking

20. **Basic Unpacking:** Given point = (10, 20), unpack the tuple into two separate variables x and y. Print both.

21. **Unpacking Record Data:** Unpack person = ("Sameer", 29, "Data Analyst") into variables name, age, and profession. Print a sentence using these variables.

22. **Swapping Variables with Tuple Unpacking:** Given a = 5 and b = 10, swap their values in a single line using tuple packing/unpacking (a, b = b, a). Print a and b.

23. **Extended Unpacking with Asterisk (**\***):** Given scores = (95, 88, 72, 64, 90):

    - Unpack the first score into highest, the last score into latest, and all middle scores into a list middle_scores using highest, \*middle_scores, latest = scores.

    - Print all three variables.

## Nested Tuples & Multi-Level Navigation

24. **Accessing Nested Tuple Elements:** Given nested_tuple = ((1, 2, 3), (4, 5, 6), (7, 8, 9)):

    - Access and print the number 5.

    - Access and print the number 9.

25. **Nested Student Record Extraction:** Given student_data = ("S101", "Aman", ("Math", 85, "Pass")):

    - Access and print the subject name ("Math").

    - Access and print the mark (85).

26. **Mutable Objects inside Immutable Tuples:** Given mixed_tuple = (10, 20, \["Python", "SQL"\]):

    - Append "Git" directly to the inner list at mixed_tuple\[2\].

    - Print mixed_tuple and state why modifying a list inside a tuple is permitted.

27. **Length of Outer vs Inner Tuples:** Given dataset = (("a", "b"), ("c", "d", "e"), ("f",)):

    - Print the length of the main tuple len(dataset).

    - Print the length of the second inner tuple len(dataset\[1\]).

## Built-in Mathematical Functions on Tuples

28. **Sum & Average of Tuple:** Given salaries = (3000, 4200, 3800, 5000), calculate the total using sum(salaries) and average using sum(salaries) / len(salaries).

29. **Min & Max Inspection:** Given metrics = (44.2, 12.8, 99.1, 33.5, 8.4), find and print the minimum value using min() and maximum value using max().

30. **Sorted Tuple Output:** Given unsorted_tuple = (42, 10, 88, 3, 25), call sorted(unsorted_tuple) to get a sorted **list**, then convert it back to a sorted tuple using tuple().

# Section 3: Hard Problems (Real-World Scenarios & Data Operations)

*Focus: Data cleaning, positional slicing, multi-step validation checks, and structural data parsing.*

31. **Out-of-Bounds Slicing Safety:**

    - Given small_tuple = (1, 2, 3).

    - Slice small_tuple\[0:100\] and print the output. Observe why slicing beyond length does NOT raise an IndexError.

32. **Checking Membership Before Index Lookup:**

    - Given database_ids = (1001, 1002, 1004, 1005).

    - Check if 1003 is in database_ids using a conditional statement (if 1003 in database_ids:).

    - If present, print its index; else print "ID 1003 not found in database".

33. **Parsing Date String via Tuple Conversion:**

    - Given a date string date_str = "2026-10-15".

    - Slice the string into year (date_str\[:4\]), month (date_str\[5:7\]), and day (date_str\[8:\]).

    - Pack these three components into a tuple date_tuple = (year, month, day). Print date_tuple.

34. **Nested Matrix Row Extraction:**

    - Given matrix = ((10, 20, 30), (40, 50, 60), (70, 80, 90)).

    - Extract the entire second row (40, 50, 60) using indexing.

    - Extract the middle element from that row (50).

35. **Replacing Elements in a Tuple Sequence:**

    - Given raw_logs = ("START", "RUNNING", "ERROR", "END").

    - Reconstruct a new tuple clean_logs where "ERROR" is replaced with "SUCCESS" using slicing and concatenation: raw_logs\[:2\] + ("SUCCESS",) + raw_logs\[3:\].

36. **Comparing Tuple Elements (Lexicographical Comparison):**

    - Given tuple1 = (1, 2, 5) and tuple2 = (1, 2, 3).

    - Evaluate tuple1 \> tuple2 and print the Boolean result.

37. **Fixed-Length Tuple Validator:**

    - Given an input tuple user_input = ("Sameer", "Delhi", "India").

    - Write a condition checking if len(user_input) == 3. If True, print "Valid 3-Field Address", else print "Invalid Field Count".

38. **Formatting Postal Code from Unpacked Tuple:**

    - Given address_tuple = ("Srinagar", "JK", "190001").

    - Unpack the tuple into city, state, zip_code.

    - Create a string location_string = city + ", " + state + " - " + zip_code. Print it.

39. **Flattening a 2D Nested Tuple (Without Loops):**

    - Given pair_tuple = ((1, 2), (3, 4), (5, 6)).

    - Flatten it into a single tuple (1, 2, 3, 4, 5, 6) using concatenation of indexed elements: pair_tuple\[0\] + pair_tuple\[1\] + pair_tuple\[2\].

40. **Tuple as Dictionary Key:**

    - Create a dictionary grid_map = {(0, 0): "Start", (0, 1): "Path", (1, 1): "Goal"}.

    - Access the value at coordinate (1, 1).

    - Explain in a comment why tuples can be used as dictionary keys while lists cannot.

41. **Padded Tuple Generation:**

    - Given data_tuple = (5, 10).

    - Pad data_tuple with trailing zeroes to make its length 5: padded_tuple = data_tuple + (0,) \* 3.

    - Print padded_tuple.

42. **Extracting Middle Element (Odd-Length Tuple):**

    - Given values = (100, 200, 300, 400, 500).

    - Calculate the middle index using mid = len(values) // 2.

    - Access and print the middle element values\[mid\].

43. **Checking for Identical First and Last Elements:**

    - Given sequence = (10, 20, 30, 40, 10).

    - Check if sequence\[0\] == sequence\[-1\] and print "Circular Sequence" if True, else "Linear Sequence".

44. **Counting Unique Appearances via Set Conversion:**

    - Given duplicate_data = (1, 2, 2, 3, 4, 4, 4, 5).

    - Convert duplicate_data to a set using set().

    - Count unique items using len(set(duplicate_data)).

45. **Multi-Field Student Filter without Loops:**

    - Given a tuple of student records:

> students = (("Aman", 85), ("Riya", 92), ("Sameer", 78))

- Access Riya's score (students\[1\]\[1\]) and check if students\[1\]\[1\] \>= 90.

- Print "Riya qualifies for scholarship" if True.

46. **Tuple Index Lookup with Offset:**

    - Given letters = ("a", "b", "c", "d", "e", "f").

    - Find the index of "c" using .index("c").

    - Access the element 2 positions ahead using letters\[idx + 2\].

47. **Swapping First and Last Tuple Items:**

    - Given numbers = (1, 2, 3, 4, 5).

    - Create a new tuple swapped = (numbers\[-1\],) + numbers\[1:-1\] + (numbers\[0\],).

    - Print swapped.

48. **Validating Data Types inside Tuple:**

    - Given sensor_data = (101, "25.4", True).

    - Check if the second element sensor_data\[1\] is a string using type(sensor_data\[1\]) == str.

    - Print "Needs Type Casting" if True.

49. **Extracting Sub-tuple via Step Slicing:**

    - Given alphabet = ("a", "b", "c", "d", "e", "f", "g", "h").

    - Extract every third element starting from index 0: alphabet\[::3\].

50. **Combining Two Unpacked Tuples:**

    - Given tup1 = (1, 2) and tup2 = (3, 4).

    - Unpack both inside a new tuple definition: combined = (\*tup1, \*tup2).

    - Print combined.

51. **Finding Second Occurrence Index:**

    - Given items = ("apple", "banana", "apple", "cherry", "apple").

    - Find the index of the first "apple" (idx1 = items.index("apple")).

    - Find the index of the second "apple" using items.index("apple", idx1 + 1).

    - Print the second index.

52. **Checking Tuple Homogeneity (All Numbers):**

    - Given sample = (10, 20, 30, 40).

    - Check if type(sample\[0\]) == type(sample\[1\]) == type(sample\[2\]) == type(sample\[3\]) == int.

    - Print "All Integer Fields" if True.
