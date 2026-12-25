## Topics Covered in this Exercise:

1.  Dictionary Creation (Empty, Key-Value Pairs, Mixed Data Types)

2.  Data Access Mechanics (\[\] vs get(), List Index vs. Dictionary Key)

3.  Adding & Updating Entries (dict\[key\] = val, update(), setdefault())

4.  Removing Data (pop(), popitem(), del, clear())

5.  Dictionary Methods (keys(), values(), items(), copy(), fromkeys())

6.  Membership & Measurement (in, not in, len())

7.  Nested Dictionaries & Multi-Level Data Navigation

# Section 1: Simple Problems (Warm-ups & Core Operations)

*Focus: basic syntax, key lookup mechanics, direct updates, and fundamental methods.*

## Creation & Direct Access

1.  **Empty Initialization:** Create an empty dictionary named user_profile using curly braces {} and another named sys_config using the dict() constructor function. Print the type of both.

2.  **Mixed Data Type Mapping:** Create a dictionary named employee containing the following keys and values:

    - "id": 101 (int)

    - "name": "Sarah" (str)

    - "skills": \["Python", "SQL"\] (list)

    - "is_active": True (bool)

> Print the full dictionary.

3.  **Key vs. Index Access:** Given data_list = \["Apple", "Banana"\] and data_dict = {"fruit1": "Apple", "fruit2": "Banana"}:

    - Access "Banana" from data_list using index position.

    - Access "Banana" from data_dict using its key.

    - Print both to highlight the difference.

4.  **Direct Key Update:** Given product = {"title": "Wireless Mouse", "price": 29.99}, update the "price" key to 24.99 directly via key assignment. Print product.

5.  **Adding New Key-Value Pair:** Given student = {"name": "Aman", "grade": "A"}, add a new key "age" with the value 21. Print student.

## Safe Access & Default Values

6.  **KeyError Avoidance:** Given inventory = {"apples": 50, "bananas": 30}, try accessing the key "oranges" using square brackets \[\] inside a try-except KeyError block, printing "Key not found" when the error is caught.

7.  **Safe Access with** get()**:** Using the same inventory dictionary, access "oranges" using the .get() method without a default specified, and print the returned value (None).

8.  **Custom Fallback with** get()**:** Retrieve the value of "grapes" from inventory using .get("grapes", 0). Print the result.

9.  **Conditional Initialization with** setdefault()**:** Given settings = {"theme": "dark"}, call settings.setdefault("language", "English") and settings.setdefault("theme", "light"). Print settings and observe why "theme" did NOT change.

10. **Length Check:** Create a dictionary country_codes = {"IN": "+91", "US": "+1", "UK": "+44"}. Print the total number of key-value pairs using len().

## Structural Removal & Views

11. **Remove by Key (**pop()**):** Given session = {"user": "Padder", "role": "Admin", "ip": "192.168.1.1"}, pop the "ip" key into a variable ip_address using .pop(). Print ip_address and session.

12. **Safe Removal with Fallback:** Given user = {"name": "Zahoor"}, use .pop("email", "N/A") to safely attempt removing "email". Print the returned result.

13. **Pop Last Inserted Item:** Given order = {"item": "Laptop", "qty": 1, "status": "Pending"}, remove the last inserted key-value pair using .popitem(). Print the removed tuple and the updated order.

14. **Keys View:** Given metrics = {"accuracy": 0.95, "loss": 0.05, "epochs": 10}, extract and print all keys using .keys().

15. **Values View:** Using the same metrics dictionary, extract and print all values using .values().

# Section 2: Medium Problems (Structured Operations & Dictionary Methods)

*Focus: batch updates, copy mechanics, structural deletions, sequence conversion, and nested dictionary traversal.*

## Bulk Operations & Copy Dynamics

16. **Bulk Update (**update()**):** Given base_config = {"host": "localhost", "port": 8000} and override_config = {"port": 8080, "debug": True}, merge override_config into base_config using .update(). Print base_config.

17. **Default Dictionary Creation (**fromkeys()**):** Given a list of user IDs user_ids = \["usr1", "usr2", "usr3"\], create a new dictionary user_status where every user ID is mapped to the initial status "Inactive" using dict.fromkeys().

18. **Default** None **Values (**fromkeys()**):** Given fields = \["first_name", "last_name", "email"\], use dict.fromkeys(fields) without a second argument. Print the resulting dictionary.

19. **Shallow Copy Isolation:** Given original = {"a": 1, "b": 2}, create a copy copied_dict = original.copy(). Modify copied_dict\["a"\] = 99. Print both dictionaries to demonstrate that original remains unchanged.

20. **Key Deletion with** del**:** Given cache = {"temp_id": 999, "data": "payload", "version": 1.0}, delete the key "temp_id" using the del statement. Print cache.

## Membership & Key Analysis

21. **Key Existence Check:** Given permissions = {"read": True, "write": False}, ask the user for a permission string and print True if it exists as a **key** in permissions using in, else False.

22. **Value Check (Avoid Common Pitfall):** Given scores = {"math": 90, "science": 85}, demonstrate why "90 in scores" evaluates to False, and how to correctly check if 90 exists using scores.values().

23. **Items View Conversion:** Given item_prices = {"apple": 1.2, "banana": 0.5}, call .items() and convert the view object into a standard Python list of tuples \[("apple", 1.2), ("banana", 0.5)\]. Print the list.

24. **Complete Dictionary Reset:** Given temp_data = {"session_id": 404, "token": "abc"}, wipe all entries using .clear(). Verify that len(temp_data) is 0.

## Nested Dictionaries

25. **Single-Level Nested Access:** Given the nested dictionary:

> company = {
>
> "dept_1": {"name": "Engineering", "team_size": 12},
>
> "dept_2": {"name": "Marketing", "team_size": 5}
>
> }

- Access and print the name of dept_1.

- Access and print the team size of dept_2.

26. **Update Value in Nested Structure:** Using the company dictionary from problem 25, change the team_size of "Engineering" to 15. Print company.

27. **Add New Key to Sub-Dictionary:** Using the company dictionary, add a new key "budget" with value 50000 inside the "dept_2" sub-dictionary. Print company.

28. **Deep Nested Navigation:** Given:

> database = {
>
> "production": {
>
> "servers": {
>
> "primary": {"ip": "10.0.0.1", "status": "active"}
>
> }
>
> }
>
> }

Write the exact chained key sequence to extract "10.0.0.1".

29. **Safely Access Nested Keys:** Write code to safely access database\["production"\]\["servers"\]\["secondary"\]\["ip"\] using nested .get() calls so it returns "IP Not Assigned" instead of throwing a KeyError.

30. **Delete Key from Sub-Dictionary:** Given app_state = {"user": {"name": "Ali", "temp_token": "xyz123"}}, delete "temp_token" from the inner "user" dictionary using del. Print app_state.

# Section 3: Hard Problems (Real-World Pipelines & Data Processing)

*Focus: state machines, non-loop calculations, record management, multi-level structural updates, and validation logic.*

31. **Nested Record Insertion Pipeline:**

    - Given students = {"S01": {"name": "Aman", "marks": {"math": 80, "eng": 75}}}.

    - Add a new subject "sci": 90 directly into "S01"'s "marks" dictionary.

    - Add a completely new student "S02" with name "Riya" and empty marks dictionary {}.

    - Print students.

32. **Dynamic Key Swapping/Renaming:**

    - Given user_data = {"fname": "Zahoor", "lname": "Padder"}.

    - Rename the key "fname" to "first_name" without losing its value or creating hardcoded re-assignments (Hint: combine .pop() with key assignment).

    - Print user_data.

33. **Safe Multi-Key Extractor Routine:**

    - Given a payload payload = {"status": 200, "data": "Success"}.

    - Extract "status", "data", and "error" into separate variables using .get(), providing "Unknown" as the default for missing keys.

    - Print all three extracted variables.

34. **Nested List inside Dictionary Update:**

    - Given course = {"title": "Python Basics", "modules": \["Variables", "Operators", "Data Types"\]}.

    - Append "Dictionaries" to the "modules" list stored under the key "modules".

    - Print course.

35. **Merging Schemas with Conditional Fallbacks:**

    - Given default_settings = {"theme": "light", "notifications": True, "volume": 50}.

    - Given user_preferences = {"theme": "dark", "volume": 80}.

    - Create final_settings as a copy of default_settings, then update it with user_preferences.

    - Ensure default_settings remains untouched.

36. **Key Existence Gatekeeper:**

    - Given request_headers = {"Content-Type": "application/json", "Authorization": "Bearer token123"}.

    - Check if BOTH "Authorization" AND "Accept" keys exist in request_headers. Print "Valid Header" if both exist, else "Missing Headers".

37. **Restructuring List of Tuples into Dictionary:**

    - Given raw_pairs = \[("cat", 1), ("dog", 2), ("bird", 3)\].

    - Convert raw_pairs directly into a dictionary pet_counts using the dict() constructor. Print pet_counts.

38. **State Counter Initialization via** setdefault()**:**

    - Given an empty dictionary page_views = {}.

    - Simulating a hit on "home_page": Use page_views.setdefault("home_page", 0) and increment its value by 1.

    - Simulate a second hit on "home_page" using the same exact logic.

    - Print page_views (should show {"home_page": 2}).

39. **In-place Value Exchange Between Keys:**

    - Given account_balances = {"user_a": 500, "user_b": 1200}.

    - Swap the values of "user_a" and "user_b" in a single line using tuple assignment. Print account_balances.

40. **Dictionary View Difference Analysis:**

    - Given schema_v1 = {"id": int, "name": str, "email": str}.

    - Given schema_v2 = {"id": int, "name": str, "email": str, "phone": str}.

    - Find the newly added key in schema_v2 by taking the set difference of their key views (schema_v2.keys() - schema_v1.keys()). Print the result.

41. **Deep Nested Dict Modification without Mutating Original Reference:**

    - Given config = {"db": {"port": 5432}}.

    - Explain/demonstrate why shallow_config = config.copy() still shares the inner {"port": 5432} reference when shallow_config\["db"\]\["port"\] = 3306 is executed.

42. **Nested Dictionary Summary Extraction:**

    - Given:

> cart = {
>
> "item1": {"name": "Book", "price": 15, "qty": 2},
>
> "item2": {"name": "Pen", "price": 2, "qty": 5}
>
> }
>
>  

- Calculate the total price of item1 (price \* qty) and item2 manually without using loops, and sum them up into total_cart_value. Print the total.

# Section 4: Special Section — Looping Through Dictionaries

*(Prerequisite: Basic* for *loop syntax)*

**Key Iteration**

43. **Iterate Over Keys (Default Behavior):**

    - Given scores = {"Alice": 85, "Bob": 92, "Charlie": 78}.

    - Write a for loop that iterates directly over scores (or scores.keys()) and prints each student's name.

44. **Key Lookup Inside Loop:**

    - Using the same scores dictionary, write a for loop over scores and print a string for each item in the format: "Student: \[Key\], Score: \[dict\[Key\]\]".

**Value Iteration**

45. **Iterate Over Values Directly:**

    - Given prices = {"apple": 1.5, "banana": 0.8, "cherry": 2.5}.

    - Write a for loop using prices.values() to calculate the total cost of all products and print total_cost.

46. **Find Max Value via Loop:**

    - Using prices.values(), write a loop to find and print the highest price in the dictionary without using the built-in max() function.

**Key + Value Iteration (**items()**)**

47. **Unpacking Keys and Values:**

    - Given stock = {"Laptop": 10, "Desktop": 5, "Tablet": 0}.

    - Write a for loop using stock.items() unpacking into item, qty. Print f"{item}: {qty} units in stock".

48. **Filter/Search during Unpacking Iteration:**

    - Using the same stock dictionary, iterate over stock.items() and print ONLY the items that are out of stock (qty == 0).

49. **Looping Through Nested Dictionary:**

    - Given:

> students = {
>
> "Aman": {"Math": 90, "Eng": 85},
>
> "Riya": {"Math": 95, "Eng": 92}
>
> }
>
>  

- Write a for loop using students.items() unpacking name, report_card. Inside the loop, print f"{name}'s Math Score: {report_card\['Math'\]}".

50. **Constructing Transformed Dictionary via Loop:**

    - Given prices_usd = {"laptop": 1000, "phone": 500, "mouse": 25}.

    - Given conversion rate usd_to_inr = 83.0.

    - Create an empty dictionary prices_inr = {}.

    - Write a for loop over prices_usd.items() to populate prices_inr with the converted INR values. Print prices_inr.
