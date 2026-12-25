**Practice Exercises: Python File I/O & Cumulative Integration**

**Topics Covered in this Exercise:**

1.  File I/O Fundamentals (open(), close())

2.  File Modes ("r" for reading, "w" for writing, "a" for appending, "r+ " for reading and writing)

3.  Reading Methods (read(), readline(), readlines())

4.  Context Manager (with statement for safe file handling)

5.  Cumulative Integration: Combining File I/O with Strings, Lists, Tuples, Dictionaries, Sets, Loops, and Functions.

*(Note: No* try-except *blocks are used in these exercises.)*

**Section 1: Simple Problems (Warm-ups & Core Syntax)**

*Focus: Basic file opening, writing, reading, closing, and using context managers.*

**Writing and Closing Files (**"w" **mode)**

1.  **Basic File Creation & Write:** Write a Python script using open("notes.txt", "w") to create a file, write the text "Python File I/O Basics" into it, and explicitly close the file using .close().

2.  **Writing Multiple Lines:** Open a file named log.skt in write mode ("w"), write two separate lines using \n, and close the file.

3.  **Overwriting Behavior:** Explain what happens to existing file content when you open an existing file in "w" mode instead of "a" mode.

**Reading Files (**"r" **mode)**

4.  **Full File Read (**read()**):** Open notes.txt in read mode ("r"), read the entire content into a variable using .read(), print it, and close the file.

5.  **Context Manager (**with **statement):** Rewrite problem 4 using the with open("notes.txt", "r") as file: syntax to demonstrate automatic file closing.

6.  **Reading a Single Line (**readline()**):** Open log.txt in read mode using a with block and use .readline() to read only the first line of the file.

7.  **Reading All Lines into a List (**readlines()**):** Open a multi-line file using a with block and read all lines into a list using .readlines(). Print the resulting list.

**Appending Files (**"a" **mode)**

8.  **Appending Data:** Open notes.txt in append mode ("a") using a with block and add a new line: "\nAppending new record.".

9.  **Verifying Append Output:** Write a function check_append() that opens notes.txt in read mode after appending and prints the updated content.

**Reading and Writing (**"r+" **mode)**

10. **Read and Write Mode (**"r+"**):** Open notes.txt in "r+" mode. Read the current contents, then write "Additional info" at the end of the file pointer. Close the file.

**File I/O Combined with Basic Data Types**

11. **Writing Numbers to File:** Given a list of integers scores = \[85, 90, 78, 92\], write a loop inside a with open("scores.txt", "w") block to write each score as a string on a new line.

12. **Reading and Type Casting:** Open scores.txt in read mode, read all lines, and use a for loop with int() to convert the read strings back into a list of integers. Calculate their average.

13. **Storing User Profile Dictionary:** Given a dictionary profile = {"name": "Zahoor", "role": "Analyst"}, write its string representation (str(profile)) into a file named profile.txt.

14. **Writing Tuple Data:** Given a tuple of records (101, "Aman", "Active"), format them into a comma-separated string and write them to record.csv.

15. **File Length Check:** Open a text file in read mode, read its content, and use len() on the string to print the total character count of the file.

**Section 2: Medium Problems (File Processing with Loops, Strings & Collections)**

*Focus: Processing file lines with loops, parsing delimited text, and combining functions with File I/O.*

**Line-by-Line Loop Processing**

16. **Line Counter:** Write a function count_lines(filename) that opens a text file in read mode, uses a for line in file: loop to count the total number of lines, and returns the count.

17. **Search for Keyword in File:** Write a function search_keyword(filename, keyword) that iterates through a file line by line and prints any line containing keyword.

18. **Filtering Blank Lines:** Given a text file containing empty lines, write a function that reads all lines and writes only non-empty lines (if line.strip():) into a new file named clean_log.txt.

19. **Line Number Appender:** Open an input file, read its lines, and write a new file numbered.txt where each line is prefixed by its line number (e.g., "1: First line").

20. **Extracting Specific Columns:** Given a comma-separated file data.csv where each line is Name,Age,Role, write a loop to read each line, split it by , (line.strip().split(",")), and print only the names.

**Functions Interfacing with Files**

21. **File Writer Function:** Define a function write_list_to_file(filename, data_list) that iterates over a list of strings and writes each item on a new line into filename.

22. **File Reader Function:** Define a function read_file_to_list(filename) that opens filename in read mode, reads all lines (stripping trailing newline characters using .strip()), and returns them as a clean list.

23. **Append Log Function:** Define a function log_message(level, message) that opens system.log in append mode and writes formatted entries like "\[LEVEL\] - Message\n".

24. **File Copy Utility:** Define a function copy_file(source, destination) that reads all content from source and writes it entirely into destination.

25. **Word Counter Function:** Define a function count_words_in_file(filename) that reads a text file, splits the entire text into words using .split(), and returns the total word count.

**Dictionaries & Sets with Files**

26. **Saving Dictionary Records:** Write a function that takes a dictionary of student scores {"Aman": 85, "Riya": 92} and saves each key-value pair into grades.txt formatted as "Aman: 85".

27. **Loading Dictionary from File:** Write a function that reads grades.txt, splits each line by ":", and reconstructs the dictionary.

28. **Unique Word Extractor (Sets):** Open a text file, read all words, convert them to lowercase, strip punctuation, and store them in a set to get a collection of unique vocabulary words used in the file.

29. **Configuration File Parser:** Create a config file settings.cfg with key-value pairs separated by = (e.g., theme=dark). Write a function that parses this file into a Python dictionary.

30. **Frequency Dictionary File Writer:** Read a text file, compute word frequencies using a dictionary, and write each word and its frequency into frequencies.txt.

**Section 3: Hard Problems (Real-World Pipelines & Multi-Domain Integration)**

*Focus: Complex data pipelines, log parsers, multi-file consolidation, and robust text processing.*

31. **CSV Log Analyzer Pipeline:**

    - Create a CSV log file server_requests.log with entries: Timestamp,Endpoint,Status.

    - Write a function analyze_logs(filename) that reads the file, parses each line, and returns a dictionary counting how many requests returned each status code (e.g., {"200": 45, "404": 3, "500": 1}).

32. **Student Grade Report Generator:**

    - Given a raw text file scores_raw.txt containing lines like Aman,90,85,88.

    - Write a function that reads each student's scores, calculates their individual average, and writes a neat report into report_card.txt formatted as: Aman - Average: 87.67.

33. **Multi-File Consolidation Utility:**

    - Write a function merge_multiple_files(output_file, \*input_files) that takes a target filename and an arbitrary number of input filenames (\*args).

    - The function should open each input file sequentially, read its content, and append it into output_file.

34. **In-File Data Replacement (Search & Replace):**

    - Write a function replace_text_in_file(filename, target_word, replacement_word) that reads the entire content of a file, replaces all occurrences of target_word with replacement_word using .replace(), and overwrites the file with the updated content.

35. **Sorted File Line Reorganizer:**

    - Write a function sort_lines_in_file(input_file, output_file) that reads all lines from an input file, sorts them alphabetically in Python using .sort() or sorted(), and writes the sorted lines into output_file.

36. **Data Partitioning Pipeline (Split by Condition):**

    - Given a file transactions.csv containing amounts and statuses (100,SUCCESS, 50,FAILED).

    - Write a function that reads the file and splits lines into two separate output files: success_tx.csv and failed_tx.csv.

37. **Simulating Database Persistence via Text Serialization:**

    - Create a simple text-based DB manager using functions:

      - save_user(username, email): Appends "username\|email" to users_db.txt.

      - get_user(username): Reads users_db.txt, searches for username, and returns their email.

38. **Password Strength Validator File Scanner:**

    - Given a file passwords.txt with one password per line.

    - Write a function that scans each password and writes valid ones (length $\geq 8$ and contains digits) into secure_passwords.txt, while writing invalid ones into rejected_passwords.txt.

39. **Markdown Report Exporter:**

    - Write a function export_to_markdown(filename, title, data_dict) that formats a Python dictionary into a professional Markdown table inside a .md text file.

40. **Duplicate Line Remover Utility:**

    - Write a function remove_duplicate_lines(input_file, output_file) that reads a text file, removes duplicate lines while preserving order using a list/set tracking mechanism, and writes the clean lines to output_file.

41. **Simulated JSON-Like Key-Value File Reader:**

    - Given a custom text database where records are stored across 3 lines: key, value, type. Write a parser function that reads the file and reconstructs a dictionary of typed values.

42. **File Chunking Utility (Batch Processing):**

    - Write a function chunk_file(filename, lines_per_chunk) that reads a large file and splits it into multiple smaller files named chunk_1.txt, chunk_2.txt, etc., containing a specified number of lines each.

43. **Student Honor Roll Filter File Pipeline:**

    - Read grades.txt (Name: Score), filter students scoring $\geq 85$, and write their names into an honor_roll.txt file using uppercase string formatting.

44. **Web Link Extractor Simulator:**

    - Given an HTML text file, write a function that scans lines for "http://" or "https://" and extracts all links into a set of unique URLs, writing them to links.txt.

45. **Multi-Column Data Aligner:**

    - Read a raw tabular text file with inconsistent spacing, clean the whitespace on each line, and write back perfectly aligned rows.

46. **Audit Trail Logger:**

    - Define a function audit_action(username, action) that appends timestamped audit logs (\[YYYY-MM-DD HH:MM:SS\] User performed Action) into audit.log.

47. **Text Summarizer File Exporter:**

    - Read a long article text file, extract the first 3 lines using .readline() inside a loop, and export them as an executive summary into summary.txt.

48. **File Integrity Hash Check Simulator:**

    - Read a file, compute a mock checksum (e.g., sum of all character ASCII codes combined with file length), and append the checksum record to the end of the file.

49. **Interactive File Note Taker:**

    - Use a while loop combined with file appending ("a" mode) to allow a user to continuously type notes until they type "QUIT", saving each note to my_notes.txt.

50. **Nested Data Report Exporter:**

    - Given a nested dictionary structure representing a company organization chart, write a recursive or looping function that traverses the dict and exports a structured text outline into org_chart.txt.

51. **Safe File Merger with Header Injection:**

    - Merge two CSV data files into one master file, ensuring that the header row from the second file is omitted so only a single master header exists at the top.

52. **Master End-to-End Data Pipeline Coordinator:**

    - Write a master function run_file_analytics_pipeline(input_path, output_path) that:

      1.  Reads raw text data from input_path.

      2.  Cleans strings (strips whitespace, filters blank lines).

      3.  Computes word frequency metrics.

      4.  Writes the final summarized analytics report into output_path.
