## Topic: String and String Methods

# Section 1: Simple Problems (Warm-ups & Core String Operations)

*Focus: Basic string methods, character counting with* len()*, string slicing/indexing, and case normalization.*

## **Case Manipulation & Formatting**

1.  **Normalize Column Name:** Prompt the user for a column header name (e.g., " Total Revenue "). Remove leading/trailing spaces using .strip() and convert it to lowercase using .lower(). Print the cleaned string.

2.  **Standardize Country Code:** Ask the user for a country code input (e.g., "usa"). Convert it to uppercase using .upper() and print it.

3.  **Password Length Checker:** Prompt the user for a account password string. Use len() to check if the length is at least 8 characters. If True, print "Valid Length", else print "Too Short".

4.  **Extract First Character:** Ask for a product status code (e.g., "A102"). Extract and print the very first character using indexing (\[0\]).

5.  **Extract Last 4 Digits:** Prompt for a credit card number string (e.g., "4532111122228888"). Use slicing (\[-4:\]) to print only the last 4 digits.

## **Basic Search & Validation Methods**

6.  **Detect Email Domain:** Ask for an email address. Use .endswith("@company.com") to check if it's an internal company email. Print "Internal User" or "External User".

7.  **Check SKU Prefix:** Prompt for a product SKU string. Use .startswith("PROMO-") to check if the item is a promotional product.

8.  **Check if Input is Numeric:** Ask the user to input a quantity. Use .isdigit() to check if the input contains only digits before converting to an integer. If False, print "Error: Invalid Quantity Input".

9.  **Find Substring Position:** Prompt for a report text line. Use .find("ERROR") to locate the index of "ERROR". If the index is not -1, print "Error Found".

10. **Clean Space Inconsistencies:** Ask for a multi-word user title (e.g., " data analyst "). Strip extra spaces on the outer edges and check if the title starts with "data".

## **Slicing & Concatenation**

11. **Extract Year from Date String:** Prompt for a date string formatted as "YYYY-MM-DD" (e.g., "2026-10-03"). Extract the first 4 characters using slicing (\[:4\]) and print "Year: YYYY".

12. **Extract Month from Date String:** Using the same "YYYY-MM-DD" format, extract characters at index 5 to 7 (\[5:7\]) to print the month number.

13. **Generate User Tag:** Ask for first_name and last_name. Combine the first letter of the first name with the full last name in lowercase (e.g., "JSmith" for "John Smith").

14. **Mask Sensitive Data:** Prompt for a 10-digit phone number string (e.g., "9876543210"). Print a masked version where the first 6 digits are replaces with asterisks: "\*\*\*\*\*\*3210".

15. **Count Occurrences:** Ask the user for a customer review paragraph. Use .count("good") to count how many times the word "good" appears.

# Section 2: Medium Problems (Data Cleaning, Cleaning Logic & Multi-Branch Checks)

*Focus: Parsing dirty data inputs, applying conditional rules based on string contents, and chain-calling string methods.*

## **Data Sanitization & Cleaning**

16. **Sanitize Currency Input:** Users often input amounts with dollar signs and commas (e.g., "\$1,250.50"). Prompt for a price string, remove "\$" and "," using .replace(), convert it to a float, and print the raw number multiplied by 1.1 (10% increase).

17. **Clean Phone Number Digits:** Ask for a phone number formatted with dashes (e.g., "555-019-2831"). Use .replace("-", "") to remove dashes, then check if .isdigit() returns True.

18. **Format Product Category Code:** Prompt for a raw category input (e.g., " ELECTRONICS_STORE "). Clean it by stripping whitespace, converting to lowercase, and replacing "\_" with a space (" ").

19. **File Extension Validator:** Prompt the user for a dataset filename (e.g., "sales_data_2026.csv").

    - If .endswith(".csv"): Print "Valid CSV File"

    - Elif .endswith(".xlsx"): Print "Valid Excel File"

    - Else: Print "Unsupported File Format"

20. **Domain Classification:** Ask for a website URL input (e.g., "\[https://www.store.com\](https://www.store.com)" or "\[http://org.edu\](http://org.edu)").

    - If .endswith(".com"): Print "Commercial Site"

    - Elif .endswith(".org"): Print "Non-Profit Site"

    - Elif .endswith(".edu"): Print "Educational Site"

    - Else: Print "Other Domain"

## **String Content Verification**

21. **Flexible Boolean Input Handler:** Prompt the user for a confirmation ("yes", "Y", "TRUE", "t"). Convert the input to .lower().strip(). If it equals "yes", "y", or "true", print "Confirmed", else print "Cancelled".

22. **Identify State Code in Address:** Ask for a city-state string (e.g., "Austin, TX"). Use .find(",") or slicing to check if the last 2 characters equal "TX".

23. **Verify Text Alpha-Only Name:** Ask for a customer's first name. Check if .isalpha() is True. If False (e.g., contains numbers or symbols), print "Name must contain letters only".

24. **Search Urgent Flag in Subject:** Prompt for an email subject line. Convert it to .upper(). If "URGENT" or "IMPORTANT" is present using the in keyword, print "High Priority Email".

25. **Department Code Parser:** Ask for an employee ID (e.g., "HR-8921" or "ENG-1042").

    - If .startswith("HR-"): Print "Human Resources"

    - Elif .startswith("ENG-"): Print "Engineering"

    - Elif .startswith("FIN-"): Print "Finance"

    - Else: Print "Unknown Department"

## **Text Transformations & Formats**

26. **Title Case Standardization:** Prompt the user for a product title typed in messy casing (e.g., "iphone 15 pro max"). Convert it using .title() and print the result.

27. **URL Security Check:** Prompt for a web link.

    - If .startswith("https://"): Print "Secure Connection"

    - Elif .startswith("http://"): Print "Insecure Connection: HTTPS required"

    - Else: Print "Invalid URL Protocol"

28. **Checking Blank or Space-Only Inputs:** Prompt the user for a comment. Strip whitespace (.strip()). If len(cleaned_comment) == 0, print "Error: Comment cannot be blank".

29. **Convert Gender Code:** Prompt for gender input ("m", "F", "male", "FEMALE"). Convert input to .lower().strip().

    - If .startswith("m"): Print "Standardized: Male"

    - Elif .startswith("f"): Print "Standardized: Female"

    - Else: Print "Standardized: Other/Unspecified"

30. **Capitalize Sentence Start:** Ask the user for a feedback response line. Ensure the first character is capitalized using .capitalize().

31. **Custom Serial Separator Replace:** Given a serial key "AB-12-CD-34", replace all dashes "-" with slashes "/" using .replace().

32. **Check Substring Case-Insensitive:** Ask for a product description and a search term. Convert both to .lower() and check if the search term is in the description.

33. **State Abbreviation Length Guard:** Prompt for a 2-letter state code. Convert to .upper().strip(). If len(code) != 2 or not code.isalpha(), print "Invalid State Code".

34. **Find Domain Name Length:** Given an email address like "user@company.org", use .find("@") to locate the @ symbol, then slice everything after @ to get the domain string. Print the domain length.

35. **Trim Leading Zeroes:** An ID code is entered as "0004920". Use .lstrip("0") to strip leading zeroes and print "Cleaned ID: 4920".

# **Section 3: Hard** Problems **(Data** Extraction**,** Multi**-Layered Validation & Parsing)**

*Focus: Advanced slicing, dynamic string parsing with* .find()*, multi-field validation trees, and chained sanitization pipelines.*

36. **Parse Full Name into First and Last Name:**

    - Prompt the user for a full name string containing two words (e.g., "Jane Doe").

    - Find the index of the space character using .find(" ").

    - Slice the first name (\[:space_index\]) and last name (\[space_index + 1:\]).

    - Print "First Name: Jane" and "Last Name: Doe".

37. **Extract Domain Name from Web Address:**

    - Prompt for a URL like "\[http://www.google.com\](http://www.google.com)".

    - Remove "http://" or "https://" using .replace().

    - Remove "www." if present using .replace().

    - Find the first "." in the remaining string and slice out the core brand name ("google").

38. **Sanitize & Validate Multi-Field CSV Line:**

    - Input string: " 1024 , Laptop , 899.99 "

    - Strip the overall string, then extract:

      - Product ID (first 4 characters)

      - Price (portion after the second comma)

    - Convert price to float and check if price \> 500.0. If True, print "High Value Product".

39. **Strict Account Number Format Inspector:**

    - Input format requirement: Must start with "ACC-", be exactly 9 characters long, and the last 5 characters must be numeric digits.

    - Prompt for an account number (e.g., "ACC-58291").

    - Validate all 3 conditions using .startswith(), len(), and .isdigit(). Print "Valid Account" or "Invalid Format".

40. **Advanced Phone Number Normalizer:**

    - Prompt for a phone input that might contain spaces, dashes, or parentheses (e.g., "(555) 234-5678").

    - Remove "(", ")", "-", and " " using chained .replace() calls.

    - Check if len(cleaned_phone) == 10 and cleaned_phone.isdigit().

    - If valid, print "Normalized: +1" + cleaned_phone.

41. **Dynamic Invoice Number Classifier:**

    - Invoice format example: "INV-2026-0094"

    - Check if string starts with "INV-".

    - Slice out the year component (index 4 to 8).

    - Convert year to int and check if year == 2026. Print "Current Year Invoice" or "Archived Invoice".

42. **Detect Spam Keyword Score in Message:**

    - Prompt for a message body. Convert to .lower().

    - Initialize spam_score = 0.

    - If "free" is in message: Add 1.

    - If "win" or "winner" is in message: Add 1.

    - If "cash" or "money" is in message: Add 1.

    - If spam_score \>= 2, print "FLAGGED AS SPAM", else print "CLEAN"

43. **Parsing Email Username and Server Type:**

    - Prompt for an email address (e.g., "john.doe@gmail.com").

    - Locate @ index using .find("@").

    - Extract username (\[:at_index\]) and domain (\[at_index + 1:\]).

    - If domain contains "gmail" or "yahoo", print "Personal Email".

    - Else: Print "Work/Custom Email".

44. **Strict Date String Format Checker (**YYYY/MM/DD**):**

    - Input string: "2026/10/03"

    - Check if len(date_str) == 10.

    - Check if character at index 4 and 7 are slashes "/".

    - Check if year portion date_str\[:4\] is numeric using .isdigit().

    - Print "Valid Date Structure" or "Malformed Date".

45. **Product SKU Serial Split & Discount Allocation:**

    - Input SKU format: "ELEC-99-DISC" or "CLOT-45-FULL"

    - Check if "DISC" is at the end using .endswith("DISC").

    - Check if the category prefix starts with "ELEC" or "CLOT".

    - If category is "ELEC" and ends with "DISC", print "20% Discount Allocated".

46. **Sanitize Dirty Currency Range Input:**

    - Prompt for a budget range input like " \$500 - \$1000 ".

    - Strip spaces, replace "\$" with "".

    - Locate index of "-".

    - Slice lower bound and upper bound, convert both to float, and calculate the midpoint budget (lower + upper) / 2.

47. **Log Entry Severity Extractor:**

    - Input log line: "\[ERROR\] 2026-10-03: Database connection failed"

    - Check if line .startswith("\[ERROR\]") or .startswith("\[WARN\]") or .startswith("\[INFO\]").

    - Extract severity level string inside brackets.

    - If level is "\[ERROR\]", print "Immediate Action Required".

48. **Formatting Postal / Zip Codes:**

    - Prompt for a zip code (e.g., "90210" or " 90210-1234 ").

    - Clean outer whitespace.

    - If len() == 5 and .isdigit() is True: Print "Standard 5-Digit Zip".

    - Elif len() == 10 and code\[5\] == "-": Print "ZIP+4 Extended Format".

    - Else: Print "Invalid Zip Code".

49. **User Mention / Hashtag Extractor:**

    - Prompt for a short tweet/post text (e.g., "#dataanalysis is cool").

    - If .startswith("#"): Print "Hashtag Topic".

    - Elif .startswith("@"): Print "User Mention".

    - Else: Print "Standard Post".

50. **Detect Double Space & Formatting Error:**

    - Prompt for an essay paragraph.

    - Use .find(" ") (two spaces) to check if the user accidentally typed double spaces.

    - If found, replace all " " with " " and print "Formatting corrected".

51. **Mask Credit Card Except First & Last Digit:**

    - Input card string: "4111222233334444" (16 digits).

    - Verify len() == 16 and .isdigit().

    - Slice first digit card\[0\], last 4 digits card\[-4:\], and fill middle with 11 asterisks ("\*" \* 11).

    - Print masked result: "4\*\*\*\*\*\*\*\*\*\*\*4444".

52. **Parsing Query String Parameters:**

    - Given a URL query string: "page=2&status=active"

    - Use .find("page=") and .find("&") to extract the page number value ("2").

    - Convert page number to int and check if page_num \> 1. If True, print "Paginated Results Page".
