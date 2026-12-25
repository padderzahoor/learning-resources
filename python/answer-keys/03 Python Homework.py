#_____Topic:____STRING AND STRING METHODS

# --- SECTION 1: SIMPLE PROBLEMS ---

# 1
header = input("Enter column header: ")
cleaned_header = header.strip().lower()
print(cleaned_header)

# 2
country = input("Enter country code: ")
print(country.upper())

# 3
pwd = input("Enter password: ")
if len(pwd) >= 8:
    print("Valid Length")
else:
    print("Too Short")

# 4
sku = input("Enter product code: ")
print("First Char:", sku[0])

# 5
card = input("Enter credit card number: ")
print("Last 4 Digits:", card[-4:])

# 6
email = input("Enter email: ")
if email.endswith("@company.com"):
    print("Internal User")
else:
    print("External User")

# 7
sku_code = input("Enter SKU: ")
if sku_code.startswith("PROMO-"):
    print("Promotional Item")

# 8
qty_str = input("Enter quantity: ")
if qty_str.isdigit():
    qty = int(qty_str)
    print("Quantity:", qty)
else:
    print("Error: Invalid Quantity Input")

# 9
text = input("Enter report line: ")
if text.find("ERROR") != -1:
    print("Error Found")

# 10
title = input("Enter title: ").strip()
if title.startswith("data"):
    print("Data Role Identified")

# 11
date_str = input("Enter date (YYYY-MM-DD): ")
year = date_str[:4]
print("Year:", year)

# 12
date_str = input("Enter date (YYYY-MM-DD): ")
month = date_str[5:7]
print("Month:", month)

# 13
first = input("Enter first name: ")
last = input("Enter last name: ")
tag = (first[0] + last).lower()
print("User Tag:", tag)

# 14
phone = input("Enter 10-digit phone: ")
masked = "******" + phone[-4:]
print("Masked Phone:", masked)

# 15
review = input("Enter review text: ")
good_count = review.lower().count("good")
print("Good Count:", good_count)


# --- SECTION 2: MEDIUM PROBLEMS ---

# 16
price_str = input("Enter price (e.g. $1,250.50): ")
clean_price = price_str.replace("$", "").replace(",", "")
numeric_price = float(clean_price)
print("Updated Price:", numeric_price * 1.1)

# 17
phone_str = input("Enter phone (555-019-2831): ")
clean_phone = phone_str.replace("-", "")
if clean_phone.isdigit():
    print("Valid Digits:", clean_phone)

# 18
raw_cat = input("Enter category: ")
cleaned_cat = raw_cat.strip().lower().replace("_", " ")
print("Clean Category:", cleaned_cat)

# 19
fname = input("Enter filename: ")
if fname.endswith(".csv"):
    print("Valid CSV File")
elif fname.endswith(".xlsx"):
    print("Valid Excel File")
else:
    print("Unsupported File Format")

# 20
url = input("Enter website URL: ")
if url.endswith(".com"):
    print("Commercial Site")
elif url.endswith(".org"):
    print("Non-Profit Site")
elif url.endswith(".edu"):
    print("Educational Site")
else:
    print("Other Domain")

# 21
confirm = input("Confirm (yes/no): ").lower().strip()
if confirm == "yes" or confirm == "y" or confirm == "true":
    print("Confirmed")
else:
    print("Cancelled")

# 22
addr = input("Enter City, State (e.g. Austin, TX): ")
if addr.endswith("TX"):
    print("Texas Resident")

# 23
fname = input("Enter first name: ")
if fname.isalpha():
    print("Valid Name")
else:
    print("Name must contain letters only")

# 24
subj = input("Enter email subject: ").upper()
if "URGENT" in subj or "IMPORTANT" in subj:
    print("High Priority Email")

# 25
emp_id = input("Enter Employee ID: ")
if emp_id.startswith("HR-"):
    print("Human Resources")
elif emp_id.startswith("ENG-"):
    print("Engineering")
elif emp_id.startswith("FIN-"):
    print("Finance")
else:
    print("Unknown Department")

# 26
title_in = input("Enter title: ")
print("Standardized:", title_in.title())

# 27
link = input("Enter link: ")
if link.startswith("https://"):
    print("Secure Connection")
elif link.startswith("http://"):
    print("Insecure Connection: HTTPS required")
else:
    print("Invalid URL Protocol")

# 28
comment = input("Enter comment: ").strip()
if len(comment) == 0:
    print("Error: Comment cannot be blank")

# 29
gender_in = input("Enter gender: ").lower().strip()
if gender_in.startswith("m"):
    print("Standardized: Male")
elif gender_in.startswith("f"):
    print("Standardized: Female")
else:
    print("Standardized: Other/Unspecified")

# 30
text = input("Enter response: ")
print(text.capitalize())

# 31
key = "AB-12-CD-34"
clean_key = key.replace("-", "/")
print(clean_key)

# 32
desc = input("Enter description: ").lower()
term = input("Enter search term: ").lower()
if term in desc:
    print("Term Found")

# 33
state = input("Enter state code: ").upper().strip()
if len(state) != 2 or not state.isalpha():
    print("Invalid State Code")
else:
    print("Valid State:", state)

# 34
email = input("Enter email: ")
at_idx = email.find("@")
domain = email[at_idx + 1:]
print("Domain Length:", len(domain))

# 35
id_str = "0004920"
cleaned_id = id_str.lstrip("0")
print("Cleaned ID:", cleaned_id)


# --- SECTION 3: HARD PROBLEMS ---

# 36
full_name = input("Enter full name (First Last): ").strip()
space_idx = full_name.find(" ")
first = full_name[:space_idx]
last = full_name[space_idx + 1:]
print("First Name:", first)
print("Last Name:", last)

# 37
url = input("Enter URL: ")
clean_url = url.replace("http://", "").replace("https://", "").replace("www.", "")
dot_idx = clean_url.find(".")
brand = clean_url[:dot_idx]
print("Brand Domain:", brand)

# 38
csv_line = "  1024 ,  Laptop , 899.99  ".strip()
# Find second comma
first_comma = csv_line.find(",")
second_comma = csv_line.find(",", first_comma + 1)
price_str = csv_line[second_comma + 1:].strip()
price = float(price_str)
if price > 500.0:
    print("High Value Product:", price)

# 39
acc_num = input("Enter Account Number: ")
if acc_num.startswith("ACC-") and len(acc_num) == 9 and acc_num[-5:].isdigit():
    print("Valid Account")
else:
    print("Invalid Format")

# 40
phone_raw = input("Enter phone: ")
clean_phone = phone_raw.replace("(", "").replace(")", "").replace("-", "").replace(" ", "")
if len(clean_phone) == 10 and clean_phone.isdigit():
    print("Normalized: +1" + clean_phone)

# 41
inv = input("Enter invoice (INV-YYYY-XXXX): ")
if inv.startswith("INV-"):
    year = int(inv[4:8])
    if year == 2026:
        print("Current Year Invoice")
    else:
        print("Archived Invoice")

# 42
msg = input("Enter message: ").lower()
spam_score = 0
if "free" in msg: spam_score += 1
if "win" in msg or "winner" in msg: spam_score += 1
if "cash" in msg or "money" in msg: spam_score += 1

if spam_score >= 2:
    print("FLAGGED AS SPAM")
else:
    print("CLEAN")

# 43
email = input("Enter email: ")
at_idx = email.find("@")
username = email[:at_idx]
domain = email[at_idx + 1:]
if "gmail" in domain or "yahoo" in domain:
    print("Personal Email")
else:
    print("Work/Custom Email")

# 44
date_in = input("Enter date (YYYY/MM/DD): ")
if len(date_in) == 10 and date_in[4] == "/" and date_in[7] == "/" and date_in[:4].isdigit():
    print("Valid Date Structure")
else:
    print("Malformed Date")

# 45
sku = input("Enter SKU: ")
if sku.startswith("ELEC") and sku.endswith("DISC"):
    print("20% Discount Allocated")

# 46
budget_raw = input("Enter budget range (e.g. $500 - $1000): ")
clean_b = budget_raw.replace(" ", "").replace("$", "")
dash_idx = clean_b.find("-")
lower = float(clean_b[:dash_idx])
upper = float(clean_b[dash_idx + 1:])
midpoint = (lower + upper) / 2
print("Midpoint Budget:", midpoint)

# 47
log_line = input("Enter log entry: ")
if log_line.startswith("[ERROR]"):
    print("Immediate Action Required")
elif log_line.startswith("[WARN]"):
    print("Warning Logged")

# 48
zip_code = input("Enter ZIP code: ").strip()
if len(zip_code) == 5 and zip_code.isdigit():
    print("Standard 5-Digit Zip")
elif len(zip_code) == 10 and zip_code[5] == "-":
    print("ZIP+4 Extended Format")
else:
    print("Invalid Zip Code")

# 49
post = input("Enter post text: ").strip()
if post.startswith("#"):
    print("Hashtag Topic")
elif post.startswith("@"):
    print("User Mention")
else:
    print("Standard Post")

# 50
essay = input("Enter text: ")
if essay.find("  ") != -1:
    essay_fixed = essay.replace("  ", " ")
    print("Formatting corrected:", essay_fixed)

# 51
card_num = input("Enter 16-digit card number: ")
if len(card_num) == 16 and card_num.isdigit():
    masked_card = card_num[0] + ("*" * 11) + card_num[-4:]
    print("Masked Card:", masked_card)

# 52
query_str = "page=2&status=active"
page_idx = query_str.find("page=")
amp_idx = query_str.find("&")
page_val = int(query_str[page_idx + 5:amp_idx])
if page_val > 1:
    print("Paginated Results Page:", page_val)