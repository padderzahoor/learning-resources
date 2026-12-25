## Python Lists & Tuples

## Topics Covered in this Exercise:

1.  Creating Lists & Tuples

2.  Indexing (Positive & Negative Indexing)

3.  Slicing Sequences (\[start:stop:step\])

4.  Mutability vs. Immutability Mechanics

5.  Adding Elements: append(), insert()

6.  Removing Elements: remove(), pop(), del, clear()

7.  Search & Count Methods: index(), count(), Membership (in, not in)

8.  Ordering Methods: sort(), reverse()

9.  Sequence Operations: Concatenation (+), Repetition (\*), len()

10. Nested Lists & Multi-Dimensional Access

11. Tuple Fundamentals & Allowed Methods (count(), index())

# Section 1: Simple Problems (Warm-ups & Core Operations)

*Focus: Direct syntax execution, fundamental indexing, basic list/tuple methods, and simple slicing.*

## List Creation & Direct Indexing

1.  **First & Last Metric:** Create a list named daily_sales with values \[1200, 1500, 900, 2100, 1800\]. Print the first element using positive indexing and the last element using negative indexing.

2.  **Dynamic Store Inventory:** Initialize an empty list called inventory. Append "Laptop", "Mouse", and "Keyboard" one by one using .append(). Print the final list.

3.  **Price Tag Update:** Create a list prices = \[19.99, 29.99, 39.99\]. Change the second item (29.99) to 24.99 directly via index assignment. Print the updated list.

4.  **Middle Insert:** Given top_cities = \["Tokyo", "New York", "London"\], insert "Paris" at index 1 using .insert(). Print the updated list.

5.  **Length Inspection:** Create a tuple named database_config containing "localhost", 5432, "admin", "secret_pass". Print the total number of items using len().

## Slicing & Sequence Operations

6.  **Quarterly Slicing:** Given months = \["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"\], use slicing to extract and print only the Q1 months (\["Jan", "Feb", "Mar"\]).

7.  **Tail Extract:** Given user_ids = \[101, 102, 103, 104, 105, 106, 107\], extract the last 3 user IDs using negative slicing.

8.  **List Concatenation:** Combine two lists dept_a = \["Alice", "Bob"\] and dept_b = \["Charlie", "David"\] into a new list all_employees using the + operator.

9.  **Banner Repetition:** Create a list marker = \["="\] and use repetition (\*) to generate a list containing 20 "=" strings.

10. **Reverse Slicing Shortcut:** Given letters = \["a", "b", "c", "d", "e"\], use slicing with a negative step (\[::-1\]) to print the reversed list without using .reverse().

## Searching & Method Basics

11. **Element Membership Check:** Given allowed_roles = \["admin", "editor", "viewer"\], ask the user for a role (str) and print True if it exists in the list using in, else False.

12. **Transaction Counter:** Given transactions = \["CR", "DR", "DR", "CR", "DR", "CR", "CR"\], use .count() to calculate and print the total number of "CR" (credit) entries.

13. **Locate Customer ID:** Given customer_queue = \[501, 502, 503, 504\], find and print the index position of ID 503 using .index().

14. **In-place Reversal:** Given rankings = \[5, 4, 3, 2, 1\], reverse the list in-place using .reverse(). Print rankings.

15. **In-place Sorting:** Given scores = \[88, 42, 95, 70, 61\], sort the list in ascending order in-place using .sort(). Print scores.

# Section 2: Medium Problems (Structured Data Manipulation & Nested Operations)

*Focus: Modifying structure, safely handling removes, nested list navigation, tuple immutability limits, and step-slicing.*

## Structural Modifications & Deletions

16. **Task Removal by Value:** Create a list pending_tasks = \["email", "report", "cleaning", "meeting"\]. Remove "cleaning" using .remove() and print the list.

17. **Queue Pop:** Given support_queue = \["Ticket_1", "Ticket_2", "Ticket_3"\], remove and store the first item ("Ticket_1") using .pop(0) into a variable current_ticket. Print current_ticket and the remaining list.

18. **Delete Slices:** Given data_samples = \[10, 20, 999, 999, 999, 30, 40\], use the del statement to delete the noisy slice \[999, 999, 999\]. Print data_samples.

19. **Cache Reset:** Create a list session_cache = \["token123", "user_data", "theme_pref"\]. Clear all items using .clear(). Print the length of session_cache.

20. **Insert at End Alternative:** Given logs = \["INFO", "WARN"\], insert "ERROR" at position len(logs) using .insert(). Verification: confirm it behaves identically to .append().

## Sub-sampling & Alternate Slicing

21. **Even-Index Extraction:** Given numbers = \[0, 1, 2, 3, 4, 5, 6, 7, 8, 9\], use slice stepping to extract all numbers at even indices (\[0, 2, 4, 6, 8\]).

22. **Odd-Index Extraction:** Using the same numbers = \[0, 1, 2, 3, 4, 5, 6, 7, 8, 9\] list, extract all numbers at odd indices (\[1, 3, 5, 7, 9\]).

23. **Descending Sort:** Given temperatures = \[22.5, 31.0, 18.2, 29.4\], sort the list in descending order using .sort(reverse=True). Print temperatures.

24. **Duplicate Value Index Search:** Given scores = \[10, 20, 30, 20, 40\], find the index of the value 20 starting search after index 2 using .index(20, 2).

## Nested Lists & Matrix Access

25. **Nested Table Cell Lookup:** Given the 2D list matrix = \[\[10, 20, 30\], \[40, 50, 60\], \[70, 80, 90\]\]:

    - Access and print the number 60.

    - Access and print the number 70.

26. **Update Nested Record:** Given employees = \[\["Emp1", "Sales", 50000\], \["Emp2", "IT", 60000\]\], update the salary of "Emp2" to 65000. Print the updated nested list.

27. **Append to Inner Sublist:** Given categories = \[\["Apple", "Banana"\], \["Carrot", "Potato"\]\], append "Broccoli" to the second inner list (vegetables). Print categories.

28. **Nested List Depth Access:** Given nested_data = \[1, \[2, \[3, 4, \[5\]\]\]\], write the exact index sequence to extract the value 5.

## Tuple Specific Rules

29. **Immutability Enforcement:** Create a tuple coordinates = (12.97, 77.59). Attempt to change coordinates\[0\] = 13.00 inside a try-except TypeError block, and print "Tuples cannot be changed!" when the error occurs.

30. **Single-Element Tuple Gotcha:** Create two variables: var1 = ("standalone") and var2 = ("standalone",). Print the type() of both variables to show the difference between a string and a single-element tuple.

31. **Tuple Indexing & Slicing:** Given rgb_color = (255, 128, 0, 0.8) (Red, Green, Blue, Alpha):

    - Extract the RGB values into a new tuple using slicing.

    - Extract the Alpha channel using negative indexing.

32. **Tuple Frequency Analysis:** Given feedback_ratings = (5, 3, 5, 4, 5, 2, 1, 5, 4), count how many users gave a rating of 5.

33. **Tuple Concatenation & Re-assignment:** Given tuple_a = (1, 2) and tuple_b = (3, 4), concatenate them to form tuple_c. Re-assign tuple_a = tuple_a + tuple_b and explain why this does NOT violate tuple immutability.

34. **Tuple Search Failure Safety:** Given valid_codes = (101, 102, 103), check if 105 is in valid_codes before calling .index(105) to avoid raising a ValueError.

# Section 3: Hard Problems (Real-World Pipelines & Complex Manipulations)

*Focus: Deeply nested list modifications, dynamic index lookups, data validation routines, and state updates.*

35. **Swap First and Last Items:** Write code to swap the first and last elements of any non-empty list dataset = \[99, 20, 30, 40, 11\] without creating a new list. Print the modified list.

36. **Value Exists and Index Removal Pipeline:**

    - Given user_tags = \["python", "sql", "html", "css", "javascript"\].

    - Ask for a tag to remove.

    - If tag exists using in, find its index using .index(), and remove it using del or .pop().

    - Otherwise, print "Tag not found".

37. **Nested Inventory Stock Update:**

    - Given warehouse = \[\["ItemA", 150\], \["ItemB", 0\], \["ItemC", 45\]\].

    - If the stock quantity of "ItemB" (at warehouse\[1\]\[1\]) is 0, change it to 50 and append "RESTOCKED" to warehouse\[1\].

    - Print the updated warehouse list.

38. **Flatten 2D List (Manual Indexing):**

    - Given grid = \[\[1, 2\], \[3, 4\], \[5, 6\]\].

    - Without using loops, construct a single flat list flat_grid = \[1, 2, 3, 4, 5, 6\] using list indexing, concatenation (+), or slicing.

39. **Replacing Slices with Different Length Lists:**

    - Given sequence = \[1, 2, 9, 9, 9, 6\].

    - Replace the slice sequence\[2:5\] (the three 9s) with \[3, 4, 5\] using slice assignment (sequence\[2:5\] = ...).

    - Print sequence.

40. **Tuple in List Modification:**

    - Given record_list = \[("ID01", "Active"), ("ID02", "Pending")\].

    - Change the status of "ID02" to "Completed". Since tuples are immutable, replace the entire tuple at index 1 with a new tuple ("ID02", "Completed"). Print record_list.

41. **List Mutability inside Tuple:**

    - Given mutable_tuple = (10, 20, \["Python", "Java"\]).

    - Append "SQL" to the nested list inside the tuple.

    - Print the tuple and explain why modifying a list inside a tuple is allowed.

42. **Out-of-Bounds Safe Slicing:**

    - Given items = \["A", "B", "C"\].

    - Print the slice items\[0:100\]. Observe and explain why this does NOT raise an IndexError, whereas items\[100\] does.

43. **Middle Element Extraction (Odd vs Even Length):**

    - Given a list data = \[10, 20, 30, 40, 50\].

    - Calculate the middle index using mid = len(data) // 2 and print the middle element.

44. **Sublist Search & Slice Replacement:**

    - Given logs = \["START", "RUNNING", "ERROR_01", "ERROR_02", "END"\].

    - Locate the index of "ERROR_01".

    - Replace "ERROR_01" and "ERROR_02" in the list with "RESOLVED" using slice assignment.

45. **Multi-Step Audit Trail Pipeline:**

    - Given audit_trail = \["login", "view_page", "click_button"\].

    - Append "logout".

    - Insert "verify_2fa" at index 1.

    - Check if "unauthorized_access" is in the list; if not, append "clean_session".

    - Print final audit_trail and its length.

46. **Rotate List Left by 1 Position:**

    - Given nums = \[1, 2, 3, 4, 5\].

    - Rotate the list left so it becomes \[2, 3, 4, 5, 1\] using slicing and concatenation.

47. **Rotate List Right by 2 Positions:**

    - Given nums = \[1, 2, 3, 4, 5\].

    - Rotate the list right by 2 positions so it becomes \[4, 5, 1, 2, 3\] using slicing and concatenation.

48. **Dynamic Priority Queue Sorting:**

    - Given tickets = \[\["T3", 3\], \["T1", 1\], \["T4", 4\], \["T2", 2\]\].

    - Sort tickets by their priority number (index 1 of sublists) in ascending order using .sort(key=lambda x: x\[1\]).

    - Print tickets.

49. **Palindrome List Check (Slicing):**

    - Given word_list = \["r", "a", "d", "a", "r"\].

    - Compare word_list with its slice reversal word_list\[::-1\] and print "Palindrome" if equal, else "Not Palindrome".

50. **Safely Popping Last Item:**

    - Given an arbitrary input list stack = \["v1", "v2", "v3"\].

    - If len(stack) \> 0, pop the top element into top_item and print it. Else print "Stack is empty".

51. **Nested Matrix Row Swap:**

    - Given matrix_3x3 = \[\[1, 2, 3\], \[4, 5, 6\], \[7, 8, 9\]\].

    - Swap row 0 and row 2 in-place using tuple unpacking assignment (matrix_3x3\[0\], matrix_3x3\[2\] = ...).

    - Print matrix_3x3.

52. **Tuple Unpacking Extraction:**

    - Given user_record = ("Zahoor", 28, "Data Analyst", "Delhi").

    - Unpack this tuple into 4 individual variables: name, age, role, location.

    - Print a statement: f"{name} is a {age}-year-old {role} living in {location}."
