# Practical Implementation
# WS01.1-P01 — String Identification
production_data = {
    "Batch ID": "B0001",
    "Product Name": "Industrial Bearing",
    "Production Date": "2026-12-09",
    "Production Line": "Line A",
    "Production Quantity": 2500,
    "Defect Quantity": 75,
    "Defect Rate": 3.0,
    "QC Status": "Passed",
    "Machine Active": True,
    "Operator ID": "000125"
}

total_data = len(production_data)
string_count = 0
no_string_count = 0

print("=" * 68)
print("STRING INDENTIFICATION REPORT".center(68))
print("=" * 68)
print(
    f"{'Field':<23} "
    f"{'Value':<23} "
    f"{'Type':<9} "
    f"{'Is String'} "
)
print("-" * 68)

for key, value in production_data.items():
    print(
        f"{key:<23} "
        f"{value:<23} "
        f"{type(value).__name__:<9} "
        f"{isinstance(value, str)}"
    )
    if isinstance(value, str):
        string_count += 1
    else:
        no_string_count += 1

print("=" * 68)

string_percentage = string_count / len(production_data) * 100
non_string_percentage = no_string_count / len(production_data) * 100

print("\nSUMMARY REPORT")
print("-" * 35)
print(f"{'Total Data':<27}: {len(production_data)}")
print(f"{'Total String':<27}: {string_count}")
print(f"{'Total Non-String':<27}: {no_string_count}")
print(f"{'String Percentage':<27}: {string_percentage}%")
print(f"{'Non-String Percentage':<27}: {non_string_percentage}%")
print("-" * 35)

# Case Study: Manufacturing Quality Inspection
inspection_product = {
    'INS001': 'Industrial Bearing',
    'INS002': "Manager's Office",
    'INS003': 'Steel Pipe 12"',
    'INS004': "Operator's Checklist",
    'INS005': 'Machine "A"',
    'INS006': "Inspector's note: \"Passed\"",
    'INS007': "Customer's request: \"Urgent\"",
    'INS008': 'Quality Control'
}

string_count = 0
non_string_count = 0
total_character = 0

print("=" * 64)
print("STRING REPRESENTATION REPORT".center(64))
print("=" * 64)
print(
    f"{'ID':<10}"
    f"{'Value':<29}"
    f"{'Type':<8}"
    f"{'Length':<8}"
    f"{'Is String'}"
)
print("-" * 64)
for key, value in inspection_product.items():
    print(
        f"{key:<10}"
        f"{value:<29}"
        f"{type(value).__name__:<8}"
        f"{len(value):<8}"
        f"{isinstance(value, str)}"
    )
    if isinstance(value, str):
        string_count += 1
        total_character += len(value)
    else:
        non_string_count += 1
    if string_count > 0:
        average_string = total_character / string_count
    else:
        average_string = 0
print("=" * 64)

average_string = total_character / string_count

print("\nSUMMARY REPORT")
print("-" * 35)
print(f"{'Total Data':<26}: {len(inspection_product)}")
print(f"{'Total String':<26}: {string_count}")
print(f"{'Total Character':<26}: {total_character}")
print(f"{'Average String Length':<26}: {average_string:.2f}")
print("-" * 35)

# Practical Implementation
# Case Study: Manufacturing Operational Reports
operational_reports = {
    'RPT001':
    '''Quality Control Defects: 2500
Status: Completed
    ''',
    'RPT002':
    """Quality Control Report Defect: 75
Status: Passed
    """,
    'RPT003':
    '''Warehouse Report Stock: 1200
Status: Available
    ''',
    'RPT004':
    """Maintenance Report Machine: A01
Status: Active
    """
}

str_count = 0
character_count = 0
total_newline_count = 0
total_lines = 0
total_charactr_excl = 0

print("=" * 70)
print("STRING INDENTIFICATION REPORT".center(70))
print("=" * 70)
print(
    f"{'ID':<9} "
    f"{'Type':<7} "
    f"{'Is String':<10} "
    f"{'Length':<9} "
    f"{'Newline':<9} "
    f"{'Lines':<7}"
    f"{'Other Chars':<13}"
)
print("-" * 70)
for key, value in operational_reports.items():
    is_string = isinstance(value, str)
    length_count = len(value)
    newline_count = value.count("\n")
    line_count = len(value.splitlines())
    other_count = length_count - newline_count
    str_count += is_string
    character_count += length_count
    total_newline_count += newline_count
    total_lines += line_count
    total_charactr_excl += other_count
    print(
        f"{key:<9} "
        f"{type(value).__name__:^7} "
        f"{str(is_string):^10} "
        f"{length_count:^9} "
        f"{newline_count:^9} "
        f"{line_count:^7} "
        f"{other_count:^13}"
    )
print("=" * 70)

average_count = character_count / len(operational_reports)
average_line = total_lines / len(operational_reports)

print("\nSUMMARY REPORT")
print("-" * 35)
print(f"{'Total Report':<27}: {len(operational_reports)}")
print(f"{'Total String':<27}: {str_count}")
print(f"{'Total Characters':<27}: {character_count}")
print(f"{'Total Newlines':<27}: {total_newline_count}")
print(f"{'Total Lines':<27}: {total_lines}")
print(f"{'Total Characters Excl. NL':<27}: {total_charactr_excl}")
print(f"{'Average Character':<27}: {average_count}")
print(f"{'Average Line':<27}: {average_line}")
print("-" * 35)

# Practical Implementation
# Case Study: Manufacturing Product Identification
product_identifiers = {
    "P001": "BRG-6205",
    "P002": "PIP-1200",
    "P003": "BLT-0085",
    "P004": "MTR-2500",
    "P005": "VLV-0150",
    "P006": "FLT-0025"
}

alphabet_characters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
numeric_characters = "0123456789"
separator_characters = "-"
character_count = 0
alpha_total = 0
numeric_total = 0
separator_total = 0

print("=" * 92)
print("STRING SEQUENCE ANALYSIS REPORT".center(92))
print("=" * 92)
print(
    f"{'ID':<9} "
    f"{'Product ID':<12} "
    f"{'Length':<9} "
    f"{'First':<7} "
    f"{'Last':<7} "
    f"{'Alpha':<7} "
    f"{'Numeric':<10} "
    f"{'Separator':<10} "
    f"{'Other':<7} "
    f"{'Valid':<7} "
)
print("-" * 92)
for key, value in product_identifiers.items():
    alpha_count = 0
    numeric_count = 0
    separator_count = 0
    other_total = 0
    for character in value:
        if character in alphabet_characters:
            alpha_count += 1
        if character in numeric_characters:
            numeric_count += 1
        if character in separator_characters:
            separator_count += 1
        else:
            other = 0
    character_count += len(value)
    alpha_total += alpha_count
    numeric_total += numeric_count
    separator_total += separator_count
    other_total += other
    is_valid = (
        alpha_count + numeric_count + separator_count + other_total == len(value)
    )
    print(
        f"{key:<9} "
        f"{value:<12} "
        f"{len(value):^9} "
        f"{value[0]:^7} "
        f"{value[-1]:^7} "
        f"{alpha_count:^7} "
        f"{numeric_count:^10} "
        f"{separator_count:^10} "
        f"{other:^7} "
        f"{str(is_valid):^7} "
    )
print("=" * 92)

alpha_percentage = alpha_total / character_count * 100
numeric_percentage = numeric_total / character_count * 100
separator_percentage = separator_total / character_count * 100
other_percentage = other_total / character_count * 100
average_string_length = character_count / len(product_identifiers)

print("-" * 34)
print("SUMMARY REPORT".center(34))
print("-" * 34)
print(f"{'Total Product':<26}: {len(product_identifiers)}")
print(f"{'Total Character':<26}: {character_count}")
print(f"{'Total Alphabet Characters':<26}: {alpha_total}")
print(f"{'Total Numeric Characters':<26}: {numeric_total}")
print(f"{'Total Separator Characters':<26}: {separator_total}")
print(f"{'Total Other Characters':<26}: {other_total}")
print(f"{'Alphabet Percentage':<26}: {alpha_percentage:.2f}%")
print(f"{'Numeric Percentage':<26}: {numeric_percentage:.2f}%")
print(f"{'Separator Percentage':<26}: {separator_percentage:.2f}%")
print(f"{'Other Percentage':<26}: {other_percentage:.2f}%")
print(f"{'Average String Length':<26}: {average_string_length:.2f}")
print("-" * 34)

# Practical Implementation
# Case Study: Manufacturing Product Code Standardization
product_identifiers = {
    "P001": "BRG-6205",
    "P002": "PIP-1200",
    "P003": "BLT-0085",
    "P004": "MTR-2500",
    "P005": "VLV-0150",
    "P006": "FLT-0025",
    "P007": "GRS_1500",
    "P008": "CBL-0010-A"
}

converted_product_identifiers = {}
change_count = 0
unchange_count = 0
character_replacement = 0
character_unreplacement = 0
original_total_character = 0
converted_total_character = 0
length_undifference = 0
length_difference = 0

print("=" * 82)
print("STRING IMMUTABILITY ANALYSIS REPORT".center(82))
print("=" * 82)
print(
    f"{'ID':<9} "
    f"{'Original':<10} "
    f"{'Converted':<10} "
    f"{'Replace':<10} "
    f"{'Changed':<10}"
    f"{'Same Obj':<10}"
    f"{'Length':<10}"
    f"{'Valid':<10}"
)
print("-" * 82)
for key, value in product_identifiers.items():
    length = len(value)
    converted = value.replace('-', '_')
    converted_product_identifiers[key] = converted
    replace_count = value.count('-')
    changed = value != converted
    same_obj = value is converted
    valid_length = length == len(converted)
    original_total_character += length
    converted_total_character += len(converted)
    if changed:
        change_count +=1
    else:
        unchange_count += 1
    if converted:
        character_replacement += 1
    else:
        character_unreplacement += 1
    print(
        f"{key:<9} "
        f"{value:<10} "
        f"{converted:<10}"
        f"{replace_count:^10}"
        f"{str(changed):^10}"
        f"{str(same_obj):^10}"
        f"{length:^10}"
        f"{str(valid_length):^10} "
    )
print("=" * 82)

transformastion_percentage = change_count / len(product_identifiers) * 100
unchange_percentage = unchange_count / len(product_identifiers) * 100
length_difference = (converted_total_character - original_total_character)

print("-" * 35)
print("SUMMARY REPORT".center(35))
print("-" * 35)
print(f"{'Total Data':<27}: {len(product_identifiers)}")
print(f"{'Total Change Data':<27}: {change_count}")
print(f'{'Total Unchange Data':<27}: {unchange_count}')
print(f"{'Total Character Replacement':<27}: {character_replacement}")
print(f"{'Original Total Character':<27}: {original_total_character}")
print(f"{'Converted Total Character':<27}: {converted_total_character}")
print(f"{'Total Length Difference':<27}: {length_difference}")
print(f"{'Tranformation Percentage':<27}: {transformastion_percentage:.2f}%")
print(f"{'Unchange Percentage':<27}: {unchange_percentage:.2f}%")
print("-" * 35)

# Practical Implementation
# Case Study: Customer Master Data Quality Assessment
customer_names = {
    "C001": "Andi Pratama",
    "C002": "",
    "C003": "   ",
    "C004": "Budi Santoso",
    "C005": None,
    "C006": "\t",
    "C007": "Dewi Lestari",
    "C008": "",
    "C009": "\n",
    "C010": "  Rina Putri  ",
    "C011": 12345,
    "C012": "Fajar Hidayat",
    "C013": False,
    "C014": " ",
    "C015": "Siti Aminah"
}

customer_name_cleaned = {}
valid_count = 0
empty_string = 0
whitespace_count = 0
missing_count = 0
invalid_type = 0

print("=" * 62)
print("CUSTOMER DATA QUALITY REPORT".center(62))
print("=" * 62)
print(
    f"{'ID':<9} "
    f"{'Original Value':<20} "
    f"{'Data Type':<13} "
    f"{'Classification':<17} "
)
print("-" * 62)
for key, value in customer_names.items():
    if value is None:
        missing_count += 1
        classification = 'Missing Value'
    elif not isinstance(value, str):
        invalid_type += 1
        classification = 'Invalid Type'
    elif value == "":
        empty_string += 1
        classification = 'Empty String'
    elif value.isspace():
        whitespace_count += 1
        classification = 'Whitespace String'
    else:
        valid_count += 1
        classification = 'Valid String'
        customer_name_cleaned[key] = value.strip()
    print(
        f"{key:<9} "
        f"{repr(value):<20} "
        f"{type(value).__name__:<13} "
        f"{classification:<17}"
    )
print("-" * 62)

valid_string_percentage_count = valid_count / len(customer_names) * 100
empty_string_percentage_count = empty_string / len(customer_names) * 100
whitespace_string_percentage_count = whitespace_count / len(customer_names) * 100
missing_value_percentage = missing_count / len(customer_names) * 100
invalid_type_percentage_count = invalid_type/ len(customer_names) * 100
total_data_issues = empty_string + whitespace_count + missing_count + invalid_type
data_issue_percentage_count = total_data_issues / len(customer_names) * 100
data_completness_count = valid_count / len(customer_names) * 100
total_data_validation = valid_count + total_data_issues == len(customer_names)

print("\nSUMMARY REPORT")
print("-" * 25)
print(f"{'Total Data':<20}: {len(customer_names)}")
print(f"{'Valid String':<20}: {valid_count}")
print(f"{'Empty String':<20}: {empty_string}")
print(f"{'Whitespace String':<20}: {whitespace_count}")
print(f"{'Missing Value':<20}: {missing_count}")
print(f"{'Invalid Type':<20}: {invalid_type}")
print("-" * 40)
print(f"{'Valid String Percentage':<31}: {valid_string_percentage_count:.2f}%")
print(f"{'Empty String Percentage':<31}: {empty_string_percentage_count:.2f}%")
print(f"{'Whitespaces String Percentage':<31}: {whitespace_string_percentage_count:.2f}%")
print(f"{'Missing Value Percentage':<31}: {missing_value_percentage:.2f}%")
print(f"{'Invalid Type Percentage':<31}: {invalid_type_percentage_count:.2f}%")
print("-" * 40)
print(f"{'Total Data Quality Issues':<31}: {total_data_issues}")
print(f"{'Data Completeness':<31}: {data_completness_count:.2f}%")
print(f"{'Data Quality Issue Percentage':<31}: {data_issue_percentage_count:.2f}%")
print(f"{'Total Data Validation':<31}: {total_data_validation}")
print("-" * 40)


print("-" * 25)
print("Final Data".center(25))
print("-" *25)
print(
    f"{'ID':<10} "
    f"{'Names'}"
)
print("-" *25)
for key, value in customer_name_cleaned.items():
    print(f"{key:<10} {value}")
print("-" *25)







