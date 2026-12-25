# Practice Exercises: Python Sets & Set Methods

## Topics Covered in this Exercise:

1.  Creating Sets (Empty Sets & Set Initialization)

2.  Adding & Updating Elements (add(), update())

3.  Removing Elements (remove(), discard(), pop(), clear())

4.  Set Mathematical Operations (Union \|, Intersection &, Difference -, Symmetric Difference ^)

5.  Utility Methods & Built-ins (len(), copy(), Membership in / not in, isdisjoint(), issubset(), issuperset())

# Section 1: Simple Problems (Warm-ups & Core Mechanics)

*Focus: Creating sets, adding/removing individual items, and checking set sizes.*

## Set Creation & Direct Modifications

1.  Empty Set Gotcha: Create an empty set named active_users using set() and an empty dictionary named user_data using {}. Print type(active_users) and type(user_data) to highlight the difference.

2.  Set Uniqueness Rule: Create a set named visitor_ids with duplicate values: {101, 102, 101, 103, 102}. Print visitor_ids and observe how duplicates are automatically handled.

3.  Adding Single Element (add()): Create a set roles = {"admin", "editor"}. Add "viewer" to the set using .add(). Print roles.

4.  Bulk Update (update()): Given existing_tags = {"python", "data"}, add multiple new tags \["sql", "excel", "power_bi"\] at once using .update(). Print existing_tags.

5.  Length & Membership Check: Given allowed_ips = {"192.168.1.1", "10.0.0.1", "172.16.0.1"}, check if "10.0.0.1" is present using the in operator and print the Boolean result. Print the total count using len().

## Safe vs. Unsafe Removals

6.  Removing Item Safely (discard()): Given skills = {"Python", "SQL", "Excel"}, remove "Excel" using .discard(). Then call .discard("Java") on a missing item. Print skills to show that .discard() does not raise an error for missing elements.

7.  Removing Item Unsafely (remove()): Given categories = {"Electronics", "Clothing", "Books"}, remove "Books" using .remove(). Print categories.

8.  Random Item Removal (pop()): Given queue_ids = {501, 502, 503, 504}, remove and return an arbitrary element using .pop() into a variable removed_id. Print removed_id and the remaining set.

9.  Clearing All Items (clear()): Given cache_tokens = {"tok_1", "tok_2", "tok_3"}, clear all elements using .clear(). Print cache_tokens and len(cache_tokens).

10. Shallow Copy Isolation (copy()): Given original_set = {1, 2, 3}, create a copy copied_set = original_set.copy(). Add 4 to copied_set. Print both sets to show that original_set remains unchanged.

# Section 2: Medium & Hard Problems (Set Mathematics & Logic Checks)

*Focus: Combining sets using mathematical operations and evaluating set relationships.*

## Mathematical Set Operations

11. Union (union() or \|): Given dept_a_skills = {"SQL", "Excel", "Python"} and dept_b_skills = {"Python", "Power BI", "Tableau"}, combine them into all_skills using the union operator \|.

12. Intersection (intersection() or &): Using the same two sets (dept_a_skills and dept_b_skills), find the shared common skills using the intersection operator & and store them in common_skills.

13. Difference (difference() or -): Find the skills that exist ONLY in dept_a_skills but NOT in dept_b_skills using the difference operator -.

14. Symmetric Difference (symmetric_difference() or ^): Find the skills that exist in either dept_a_skills or dept_b_skills, but NOT in both, using the symmetric difference operator ^.

15. In-place Difference Update (difference_update()): Given master_inventory = {"ItemA", "ItemB", "ItemC", "ItemD"} and sold_items = {"ItemB", "ItemD"}, update master_inventory in-place by removing all sold items using .difference_update(). Print master_inventory.

## Relationship Testing & Data Cleaning

16. Subset Verification (issubset() or \<=): Given required_permissions = {"read", "write"} and user_permissions = {"read", "write", "execute", "admin"}, check if required_permissions is a subset of user_permissions using .issubset(). Print the result.

17. Superset Verification (issuperset() or \>=): Check if user_permissions is a superset of required_permissions using .issuperset().

18. Disjoint Sets (isdisjoint()): Given blacklisted_ips = {"10.0.0.5", "10.0.0.6"} and incoming_ips = {"192.168.1.10", "192.168.1.11"}, check if there are no common elements between them using .isdisjoint(). Print the Boolean result.

19. Deduplicating a List via Set Conversion: Given a list with duplicates raw_user_ids = \[101, 105, 102, 101, 108, 105, 102\], convert it to a set to remove duplicates, then convert it back to a list named clean_user_ids. Print clean_user_ids.

20. Auditing Shared vs Unique Email Subscribers: Given two customer list sets:

    - newsletter_subscribers = {"a@test.com", "b@test.com", "c@test.com"}

    - promo_subscribers = {"b@test.com", "c@test.com", "d@test.com"}

    - Calculate total unique customers across both lists using len(newsletter_subscribers \| promo_subscribers).

    - Calculate customers subscribed to both lists using len(newsletter_subscribers & promo_subscribers).

    - Print both values.
