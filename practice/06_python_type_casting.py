# TC01.1 — Definition and Purpose

opening_stock = "120"
stock_in = "50"
stock_out = "30"

# Type Casting
opening_stock_int = int(opening_stock)
stock_in_int = int(stock_in)
stock_out_int = int(stock_out)

# Inventory Calculation
closing_stock = opening_stock_int + stock_in_int - stock_out_int

print("=" * 40)
print("INVENTORY STOCK CALCULATION")
print("=" * 40)

print(f"{'Opening Stock':<20}: {opening_stock_int}")
print(f"{'Stock In':<20}: {stock_in_int}")
print(f"{'Stock Out':<20}: {stock_out_int}")
print(f"{'Closing Stock':<20}: {closing_stock}")

# TC01.2 — Implicit Type Conversion

quantity = 120
unit_price = 15000.50
discount_rate = 0.05

gross_value = quantity * unit_price
discount_value = gross_value * discount_rate
net_value = gross_value - discount_value

print("=" * 45)
print("INVENTORY VALUATION")
print("=" * 45)

print(f"{'Quantity':<20}: {quantity}")
print(f"{'Unit Price':<20}: {unit_price:,.2f}")
print(f"{'Gross Value':<20}: {gross_value:,.2f}")
print(f"{'Discount Value':<20}: {discount_value:,.2f}")
print(f"{'Net Value':<20}: {net_value:,.2f}")

print("\nDATA TYPE INSPECTION")

print(f"{'Quantity':<20}: {type(quantity).__name__}")
print(f"{'Unit Price':<20}: {type(unit_price).__name__}")
print(f"{'Gross Value':<20}: {type(gross_value).__name__}")
print(f"{'Discount Value':<20}: {type(discount_value).__name__}")
print(f"{'Net Value':<20}: {type(net_value)}") # __name__ berfungsi untuk mengambil nama class

# TC01.3 — Explicit Type Conversion
# TC01.3-P01 — Inventory Data Standardization

raw_inventory = {
    "product_id": 1001,
    "product_name": "Bearing",
    "opening_stock": "120",
    "stock_in": "50",
    "stock_out": "30",
    "unit_price": "15000.50",
    "is_active": 1
}

# Explicit Type Conversion
inventory = {
    "product_id": str(raw_inventory["product_id"]),
    "product_name": raw_inventory["product_name"],
    "opening_stock": int(raw_inventory["opening_stock"]),
    "stock_in": int(raw_inventory["stock_in"]),
    "stock_out": int(raw_inventory["stock_out"]),
    "unit_price": float(raw_inventory["unit_price"]),
    "is_active": bool(raw_inventory["is_active"])
}

# Inventory Calculation
closing_stock = (
    inventory["opening_stock"]
    + inventory["stock_in"]
    - inventory["stock_out"]
)

inventory_value = closing_stock * inventory["unit_price"]

# Inventory Report
print("=" * 50)
print("ORIGINAL TYPE")
print("=" * 50)

for key, value in raw_inventory.items():
    print(f"{key:<20}: {value} {type(value)}")
print("=" * 50)
print("INVENTORY DATA STANDARDIZATION")
print("=" * 50)

for key, value in inventory.items():
    print(f"{key:<20}: {value} {type(value)}")

# TC01.3 - Explicit Type Conversion
# Penerapan Looping
print("=" * 85)
print("INVENTORY DATA STANDARDIZATION")
print("=" * 85)

print(f"{'Field':<20} | {'Original Value':<15} | {'Type':<8} | {'Converted Value':<15} | {'Type':<8}")

print("-" * 85)

for key, value in raw_inventory.items():
    converted_value = inventory[key]

    print(
        f"{key:<20} | "
        f"{str(value):<15} | "
        f"{type(value).__name__:<8} | "
        f"{str(converted_value):<15} | "
        f"{type(converted_value).__name__:<8}"
    )

print("=" * 85)

print("-" * 50)
print(f"{'Closing Stock':<20}: {closing_stock}")
print(f"{'Inventory Value':<20}: {inventory_value:,.2f}")

# TC01.4 — Type Inspection with type()
# TC01.4-P01 — Inventory Data Type Inspection

raw_inventory = {
    "product_id": 1001,
    "product_name": "Bearing",
    "opening_stock": "120",
    "stock_in": "50",
    "stock_out": "30",
    "unit_price": "15000.50",
    "is_active": 1
}

expected_types = {
    "product_id": str,
    "product_name": str,
    "opening_stock": int,
    "stock_in": int,
    "stock_out": int,
    "unit_price": float,
    "is_active": bool
}

valid_count = 0
invalid_count = 0

print(
    f"{'Field':<20} |"
    f"{'Value':<15} |"
    f"{'Actual Type':<12} |"
    f"{'Expected Type':<15} |"
    f"{'Status':<8} |"
)

print("-" * 85)

for key, value in raw_inventory.items():

    actual_type = type(value)
    expected_type = expected_types[key] #[] untuk mengakses key berdasarkan key pada dictionary

    if actual_type is expected_type:
        status = 'Valid'
        valid_count += 1
    else:
        status = 'Invalid'
        invalid_count += 1

    print(
        f"{key:<20} |"
        f"{str(value):<15} |"
        f"{actual_type.__name__:<12} |"
        f"{expected_type.__name__:<15} |"
        f"{status:<8}"
    )

print(f"\nCount Valid : {valid_count}")
print(f"Invalid Count : {invalid_count}")
print("=" * 85)

total_field = len(raw_inventory)

valid_percentage = valid_count / total_field *100
invalid_percentage = invalid_count / total_field * 100

print("\nDATA TYPE VALIDITY SUMMARY")
print("-" * 40)

print(f"{'Total Field':<25}: {total_field}")
print(f"{'Valid Field':<25}: {valid_count}")
print(f"{'Invalid Field':<25}: {invalid_count}")
print(f"{'Valid Percentage':<25}: {valid_percentage:,.2f}%")
print(f"{'Invalid Percentage':<25}: {invalid_percentage:,.2f}%")

# TC01.5 — Type Validation with isinstance()

inventory = {
    "product_id": "1001",
    "product_name": "Bearing",
    "opening_stock": 120,
    "stock_in": 50,
    "stock_out": True,
    "unit_price": 15000.50,
    "is_active": True
}

expected_types = {
    "product_id": str,
    "product_name": str,
    "opening_stock": int,
    "stock_in": int,
    "stock_out": int,
    "unit_price": float,
    "is_active": bool
}

# Type Validation and Reporting
print("=" * 85)
print("INVENTORY TYPE VALIDATION")
print("=" * 85)

print(
    f"{'Field':<20} | "
    f"{'Value':<12} | "
    f"{'Actual Type':<12} | "
    f"{'type()':<10} | "
    f"{'isinstance()':<12}"
)

print('-' * 85)

for key, value in inventory.items():

    expected_type = expected_types[key]

    type_validation = type(value) is expected_type
    isinstance_validation = isinstance(value, expected_type)

    print(
        f"{key:<20} |"
        f"{str(value):<12} |"
        f"{type(value).__name__:<12} |"
        f"{str(type_validation):<10} |"
        f"{str(isinstance_validation):<12}"
    )

print("=" * 85)

# Independen Coding Practice
raw_production = {
    "batch_id": 20261207,
    "product_name": "Industrial Bearing",
    "total_production": "2500",
    "defective_products": "75",
    "production_hours": "8.5",
    "unit_production_cost": "12500.50",
    "is_completed": 1
}

expected_types = {
    "batch_id": str,
    "product_name": str,
    "total_production": int,
    "defective_products": int,
    "production_hours": float,
    "unit_production_cost": float,
    "is_completed": bool
}

valid_count = 0
invalid_count = 0

print("=" * 110)
print(f"{'INVENTORY TYPE REPORT':^90}")
print("=" * 110)

print(
    f"{'Field':<20} | "
    f"{'Original Value':<18} | "
    f"{'Original Type':<10} | "
    f"{'Converted Value':<18} | "
    f"{'Converted Type':<10} | "
    f"{'Status':<8} | "
    f"{'type()':<10} | "
    f"{'isinstance()':<10} | "
    f"{'type() Final':<10} | "
    f"{'isinstance() Final':<10} | "
)
print("-" * 110)

production = {}

type_valid_count = 0
type_invalid_count = 0

isinstance_valid_count = 0
isinstance_invalid_count = 0

for key, value in raw_production.items():
    expected_type = expected_types[key]
    converted_value = expected_type(value)

    production[key] = converted_value

    actual_type = type(value)

    type_validation = type(value) is expected_type
    isinstance_validation = isinstance(value, expected_type)

    type_validation_final = type(converted_value) is expected_type
    isinstance_validation_final = isinstance(converted_value, expected_type)

    # if actual_type is expected_type:
    if type_validation: # sintaks lebih efisien
        status = 'Valid'
        valid_count += 1
    else:
        status = 'Invalid'
        invalid_count += 1
    if type_validation_final:
        type_valid_count += 1
    else:
        statu = 'Invalid'
    if isinstance_validation_final:
        isinstance_valid_count += 1
    else:
        isinstance_invalid_count += 1

    print(
        f"{key:<20} | "
        f"{str(value):<18} | "
        f"{actual_type.__name__:<13} | "
        f"{str(converted_value):<18} | "
        f"{type(converted_value).__name__:<14} | "
        f"{status:<8} | "
        f"{str(type_validation):<10} | "
        f"{str(isinstance_validation):<12} | "
        f"{str(type_validation_final):<10} | "
        f"{str(isinstance_validation_final):<10} | "
        # f"{expected_type}" # sintaks ini mengambil tipe data
    )
print(f"{'Valid Count':<10}: {valid_count}")
print(f"{'Invalid Count':<10}: {invalid_count}")
print("-" * 50)
print(f"{'Final Validation Summary'}")
print("-" * 50)
print(f"{'Type Valid Count':<10}: {type_valid_count}")
print(f"{'Type Invalid Count':<10}: {type_invalid_count}")
print(f"{'Isinstance Valid Count':<10}: {isinstance_valid_count}")
print(f"{'Isinstance Invalid Count':<10}: {isinstance_invalid_count}")
print("=" * 110)
print(production)

total_field = len(raw_production)

valid_percentage = valid_count / total_field * 100
invalid_percentage = invalid_count / total_field * 100

print("\nDATA TYPE PERCENTAGE SUMMAARY")
print("-" * 110)

print(f"{'Total Field':<20}: {total_field}")
print(f"{'Valid Field':<20}: {valid_count}")
print(f"{'Invalid Field':<20}: {invalid_count}")
print(f"{'Valid Percentage':<20}: {valid_percentage:,.2f}%")
print(f"{'Invalid Percentage':<20}: {invalid_percentage:,.2f}%")

print("=" * 60)
print(f"{'PRODUCTION PERFORMANCE ANALYSIS':^60}")
print("=" * 60)

# Dictionary Access
total_production = production["total_production"]
defective_products = production["defective_products"]
production_hours = production["production_hours"]
unit_production_cost = production["unit_production_cost"]

# Production Performance Calculation
good_products = total_production - defective_products

defect_rate = defective_products / total_production * 100

yield_rate = good_products / total_production * 100

production_per_hour = total_production / production_hours

total_production_cost = total_production * unit_production_cost

defective_production_cost = defective_products * unit_production_cost

# Production Performance Report
print(f"{'Total Production':<30}: {total_production:,}")
print(f"{'Defective Products':<30}: {defective_products:,}")
print(f"{'Good Products':<30}: {good_products:,}")
print(f"{'Defect Rate':<30}: {defect_rate:,.2f}%")
print(f"{'Yield Rate':<30}: {yield_rate:,.2f}%")
print(f"{'Production per Hour':<30}: {production_per_hour:,.2f}")
print(f"{'Total Production Cost':<30}: Rp{total_production_cost:,.2f}")
print(f"{'Defective Production Cost':<30}: Rp{defective_production_cost:,.2f}")

print("=" * 60)