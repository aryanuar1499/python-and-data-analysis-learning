import sys

print(sys.hash_info)


# Evaluasi Konseptual — D01.1-Q1

inventory = {
    "product_id": "P002",
    "product_name": "Product B",
    "quantity": 40,
    "warehouse": "WH001"
}

print(inventory["quantity"])

# Evaluasi Lanjutan — D01.1-Q2

inventory = {
    "product_id": "P002",
    "product_name": "Product B",
    "quantity": 40,
    "warehouse": "WH001"
}

print(inventory["warehouse"])
print(inventory["product_id"])
# print(inventory[0]) # Error

# Evaluasi Penguatan — D01.1-Q3

products = {
    10: "Product A",
    20: "Product B",
    30: "Product C"
}

print(products[20])
# print(products[1]) # Error

# D01.2.1-Q1

product = {
    "name": "Product A",
    "quantity": 15
}

product["quantity"] = 30
product["name"] = "Product B"

print(product)

# D01.2.2-Q1 — Unique Keys

stock = {
    "P001": 10,
    "P002": 20,
    "P003": 10,
    "P002": 50
}

print(stock)
print(len(stock))
print(stock["P002"])

# D01.2.2-Q2

stock = {
    "P001": 10,
    "P002": 20,
    "P003": 30
}

stock["P002"] = 50
stock["P004"] = 10
stock["P001"] = 100

print(stock)
print(len(stock))

# D01.2.2-Q2.1

stock = {
    "P001": 10,
    "P002": 20
}

id_before = id(stock)

stock["P003"] = 30
stock["P001"] = 50

id_after = id(stock)

print(stock)
print(len(stock))
print(id_before == id_after)

# D01.2.3-Q1 — Hashable Key

product = {
    "name": "Product A",
    100: "Product B",
    (10, 20): "Product C",
}

print(product["name"])
print(product[100])
print(product[(10, 20)])
print(len(product))

product = {
    "name": "Product A",
    100: "Product B",
    (10, 20): "Product C",
    #(10, 30): 10
    #(10, 30): [10, 30, 40]
    #[10, 30]: "Product D"   # Unhasable key
    (10, 30): {"stock": 10}
}

print(product["name"])
print(product[100])
print(product[(10, 20)])
#print(product[(10, 30)])
#print(product[(10, 30)])
#print(product[[10, 30]])
print(product[(10, 30)])
print(len(product))

# D01.2.3-E1
# Lesson 01.2.3 — Hashable Keys
# Experiment 01 — Hash Function

print(hash(10))
print(hash(20))
print(hash("P001"))
print(hash((10, 20)))

# # Experiment 02 — Hashable vs Unhashable Objects

# numbers_tuple = (10, 20)
# numbers_list = [10, 20]
# number_dic = {10, 20}

# print(hash(numbers_tuple))
# print(hash(numbers_list))
# print(hash(number_dic))

# Experiment 03 — Nested Tuple Hashability

tuple_a = (10, 20, 30)
tuple_b = (10, 20, (30, 40)) # Immutable / Hashable
tuple_c = (10, 20, [30, 40]) # Immutable elemen di dalamnya mutable

print(hash(tuple_a))
print(len(tuple_a))
print(hash(tuple_b))
print(len(tuple_b))
print(len(tuple_c))
print(hash(tuple_c))
''''
pada tuple_c, tuple bersifat hashable dan immutable akan tetapi
karena ada tambahan item List maka tuple terbaca unhasable, akan
tetapi sifat tuple_c tetap hashable jika Objek Item List tersebut
di hilangkan
'''

# Remedial 01 — Nested Tuple Hashability

product = ("P001", 100, [10, 20])

product[2].append(30)
# product[2] = [50, 60] # TypeError: karena 'tuple' does not suppurt assigment
# product_b = product.copy()
# product_b[2].append(30)

print(len(product)) # 3
print(product) # ("P001", 100, [10, 20])
# print(product_b) # ("P001", 100, [10, 20, 30]) # 'tuple' object has no attribute 'copy'
print(hash(product)) # TypeError: unhashable type: list

# Experiment 03 — Nested Tuple Hashability

tuple_a = (10, 20, 30)
tuple_b = (10, 20, (30, 40))
tuple_c = (10, 20, [30, 40])

print("Tuple A:")
print("Length:", len(tuple_a))
print("Hash:", hash(tuple_a))

print("\nTuple B:")
print("Length:", len(tuple_b))
print("Hash:", hash(tuple_b))

print("\nTuple C:")
print("Length:", len(tuple_c))
print("Before Mutation:", tuple_c)

tuple_c[2].append(50)

print("After Mutation:", tuple_c)
print("Length After Mutation:", len(tuple_c))
print("Hash:", hash(tuple_c))

# D01.2.3 — HC01 Runtime Validation
# Dari percobaan ini hash merupakan objek yang harus tetap konsisten dan tidak mutable

a = (10, 20, 30)

hash_1 = hash(a)
hash = hash(a)
hash_3 = hash(a)

print(hash_1)
print(hash)
print(hash_3)

print(hash_1 == hash)
print(hash == hash_3)
#---------------------------#
a = tuple([10, 20, 30])
b = tuple([10, 20, 30])

print("Equality:", a == b)
print("Identity:", a is b)

print("ID A:", id(a))
print("ID B:", id(b))

print("Hash A:", hash(a))
print("Hash B:", hash(b))

print("Hash Equality:", hash(a) == hash(b))
#-----------------------------#
a = -1
b = -2

print("Value A:", a)
print("Value B:", b)

print("Equality:", a == b)
print("Identity:", a is b)

print("Hash A:", hash(a))
print("Hash B:", hash(b))

print("Hash Equality:", hash(a) == hash(b))


# HC04.1 — Hash Consistency Within a Process

product_id = "P001"

hash_1 = hash(product_id)
hash = hash(product_id)
hash_3 = hash(product_id)

print("Product ID:", product_id)
print("Data Type:", type(product_id))

print("Hash 1:", hash_1)
print("Hash 2:", hash)
print("Hash 3:", hash_3)

print("Hash Equality:", hash_1 == hash == hash_3)
'''
pada praktik di atas menunjukkan bahwa setiap
hash di jalankan ulang value yang di hasilkan
dapat berubah akan tetapi juga bisa sama dengan proses sebelumnya
Berikut hasil hash setiap kali di jalankan ulang
Hash Proses 1
Product ID: P001
Data Type: <class 'str'>
Hash 1: -8072486040704242379
Hash 2: -8072486040704242379
Hash 3: -8072486040704242379
Hash Equality: True

Hash Proses 2
Product ID: P001
Data Type: <class 'str'>
Hash 1: -3082393342706609634
Hash 2: -3082393342706609634
Hash 3: -3082393342706609634
Hash Equality: True

Hash Proses 3
Product ID: P001
Data Type: <class 'str'>
Hash 1: -9070130552989463513
Hash 2: -9070130552989463513
Hash 3: -9070130552989463513
Hash Equality: True

Hash Proses 4
Product ID: P001
Data Type: <class 'str'>
Hash 1: -9070130552989463513
Hash 2: -9070130552989463513
Hash 3: -9070130552989463513
Hash Equality: True
'''

# HC04.5: PYTHONHASHSEED
product_a = "P001"
product_b = "P001"
product_c = "P002"

print("Nilai Hash Product a:", hash(product_a))
print("Nilai Hash Product b:", hash(product_b))
print("Nilai Hash Product c:", hash(product_c))

print("Equality A-B:", product_a == product_b)
print("Equality A-C:", product_a == product_c)

print("Hash Equality A-B:", hash(product_a) == hash(product_b))
print("Hash Equality A-C:", hash(product_a) == hash(product_c))
'''
Percobaan Hash Randomization

Hasil Percobaan 1
Equality A-B: True
Equality A-C: False
Hash Equality A-B: True
Hash Equality A-C: False

Hasil Percobaan 2 dengan menampilkan nilai hash
Nilai Hash Product a: 4598577247678937965
Nilai Hash Product b: 4598577247678937965
Nilai Hash Product c: -7159052792352747345
Equality A-B: True
Equality A-C: False
Hash Equality A-B: True
Hash Equality A-C: False

Hasil percobaan 3 dengan menampilkan nilai hash
Nilai Hash Product a: -2872736527100569724
Nilai Hash Product b: -2872736527100569724
Nilai Hash Product c: -612492683391647011
Equality A-B: True
Equality A-C: False
Hash Equality A-B: True
Hash Equality A-C: False
'''

key_a = "P001"
key_b = 1001
key_c = ("WH001", "P001")
key_d = ["WH001", "P001"]
key_e = ("WH001", ["P001", "P002"])
key_f = ("WH001", ("P001", "P002"))
key_g = {"warehouse": "WH001", "product": "P001"}
key_h = frozenset(["WH001", "P001"])

type_a = type(key_a)
type_b = type(key_b)
type_c = type(key_c)
type_d = type(key_d)
type_e = type(key_e)
type_f = type(key_f)
type_g = type(key_g)

print(f"{'Data Type a':<20}: {type_a}")
print(f"{'Data Type b':<20}: {type_b}")
print(f"{'Data Type c':<20}: {type_c}")
print(f"{'Data Type d':<20}: {type_d}")
print(f"{'Data Type e':<20}: {type_e}")
print(f"{'Data Type f':<20}: {type_f}")
print(f"{'Data Type g':<20}: {type_g}")
print(f"{'Data Type h':<20}: {key_h}")

# Exception Handling

key = ["WH001", "P001"]

try: # Code yang berpotensi menghasilkan error
    hash(key)
    print("Valid Key")
except TypeError: # Code yang dijalankan ketika terjadi TypeError
    print("Invalid Key")
# Dictionaries Key Validity Analysis

# 1. Candidate Dictionaries Keys
key_a = "P001"
key_b = 1001
key_c = ("WH001", "P001")
key_d = ["WH001", "P001"]
key_e = ("WH001", ["P001", "P002"])
key_f = ("WH001", ("P001", "P002"))
key_g = {"warehouse": "WH001", "product": "P001"}
key_h = frozenset(["WH001", "P001"]) # frozenset ini digunakan untuk mengubah elemen menjadi immutable

# 2. Collect Candidate Keys
candidate_keys = [
    key_a,
    key_b,
    key_c,
    key_d,
    key_e,
    key_f,
    key_g,
    key_h
]

# 3. Initialize Accumulator
valid_count = 0
invalid_count = 0

# 4. Dictionaries Key Validation
print("Dictionary Key Classification")
print("=" * 70)
for key in candidate_keys:
    try:
        hash(key)
        valid_count += 1
        status = "Valid"
    except TypeError:
        invalid_count += 1
        status = "Invalid"

    print(f"{type(key).__name__:<12} | {status:<8} | {key}")
print("=" * 70)

# 5. Statistical Calculation
total_keys = len(candidate_keys)

valid_percentage = valid_count / total_keys * 100
invalid_percentage = invalid_count / total_keys * 100

# 6. Count Validation
count_validation = (
    valid_count + invalid_count == total_keys
)

# 7. Display Report
print("Dictionary Key Validity Analysis")
print("=" * 40)

print(f"{'Total Candiddate Key':<20}: {total_keys}")
print(f"{'Valid Keys':<20}: {valid_count}")
print(f"{'Invalid Keys':<20}: {invalid_count}")
print(f"{'Valid Percentage':<20}: {valid_percentage}%")
print(f"{'Invalid Percentage':<20}: {invalid_percentage:.2f}%")

print("=" * 40)
print(f"{'Count Validation':<20}: {count_validation}")

# Dictionary Key Uniqueness Analysis

inventory_data = [
    ("WH001", "P001", 120),
    ("WH001", "P002", 82),
    ("WH002", "P001", 75),
    ("WH002", "P002", 40),
    ("WH001", "P002", 82) # Percobaan tambahan duplikasi data
]

single_key_stock = {}
composite_key_stock = {}

for warehouse_id, product_id, quantity in inventory_data:

    single_key_stock[product_id] = quantity
    composite_key_stock[(warehouse_id, product_id)] = quantity

# Single Key Report
print("Single Key Report")
print("=" * 50)

for key, value in single_key_stock.items():
    print(f"{key} : {value}")

print(f"{'Total Record':<5}: {len(single_key_stock)}")
print(f"{'Total Stock':<5}: {sum(single_key_stock.values())}")

# Composite Key Report
print("\nComposite Key Inventory")
print("=" * 50)

for key, value in composite_key_stock.items():
    print(f"{key} : {value}")

print(f"{'Total Records':<10}: {len(composite_key_stock)}")
print(f"{'Total Stock':<10}: {sum(composite_key_stock.values())}")
# -- Penambahan deteksi duplikasi data -- #

inventory_data = [
    ("WH001", "P001", 120),
    ("WH001", "P002", 82),
    ("WH002", "P001", 75),
    ("WH002", "P002", 40),
    ("WH001", "P002", 82), # Percobaan tambahan duplikasi data
    ("WH002", "P002", 40), # Percobaan tambahan duplikasi data kedua
    ("WH001", "P002", 41)  # Percobaan penambahaan data dengan quantity berbeda

]

single_key_stock = {}
composite_key_stock = {}

for warehouse_id, product_id, quantity in inventory_data:

    single_key_stock[product_id] = quantity
    composite_key = (warehouse_id, product_id)

    if composite_key in composite_key_stock:
        print(f"Duplicate Key Detected: {composite_key}")

    composite_key_stock[composite_key] = quantity

# Single Key Report
print("Single Key Report")
print("=" * 50)

for key, value in single_key_stock.items():
    print(f"{key} : {value}")

print(f"{'Total Record':<5}: {len(single_key_stock)}")
print(f"{'Total Stock':<5}: {sum(single_key_stock.values())}")

# Composite Key Report
print("\nComposite Key Inventory")
print("=" * 50)

for key, value in composite_key_stock.items():
    print(f"{key} : {value}")

print(f"{'Total Records':<10}: {len(composite_key_stock)}")
print(f"{'Total Stock':<10}: {sum(composite_key_stock.values())}")
# -- Advanced Duplication Detected -- #

inventory_data = [
    ("WH001", "P001", 120),
    ("WH001", "P002", 82),
    ("WH002", "P001", 75),
    ("WH002", "P002", 40),
    ("WH001", "P002", 82), # Percobaan tambahan duplikasi data
    ("WH002", "P002", 40), # Percobaan tambahan duplikasi data kedua
    ("WH001", "P002", 41)  # Percobaan penambahaan data dengan quantity berbeda

]

# inventory_data = [
#     ("WH001", "P001", 120),
#     ("WH001", "P002", 82),
#     ("WH002", "P001", 75),
#     ("WH002", "P002", 40),
#     ("WH001", "P002", 82),
#     ("WH001", "P002", 90)
# ] # dataset baru

single_key_stock = {}
composite_key_stock = {}

for warehouse_id, product_id, quantity in inventory_data:

    single_key_stock[product_id] = quantity
    composite_key = (warehouse_id, product_id)

    if composite_key in composite_key_stock:
        old_quantity = composite_key_stock[composite_key]

        if old_quantity == quantity:
            print(f"Exact Duplicate: {composite_key}")

        else:
            print(f"Conflict Duplicate: {composite_key}")
            print(f"Old Quantity: {old_quantity}")
            print(f"New Quantity: {quantity}")

    composite_key_stock[composite_key] = quantity

# Single Key Report
print("Single Key Report")
print("=" * 50)

for key, value in single_key_stock.items():
    print(f"{key} : {value}")

print(f"{'Total Record':<15}: {len(single_key_stock)}")
print(f"{'Total Stock':<15}: {sum(single_key_stock.values())}")

# Composite Key Report
print("\nComposite Key Inventory")
print("=" * 50)

for key, value in composite_key_stock.items():
    print(f"{key} : {value}")

print(f"{'Total Records':<15}: {len(composite_key_stock)}")
print(f"{'Total Stock':<15}: {sum(composite_key_stock.values())}")

# ==================================================
# Lesson 01.2.4 - Insertion Order
# ==================================================

# IO01 - Insertion Order Runtime Experiment

stock = {
    "P003": 30,
    "P001": 10,
    "P002": 20
}

print("Initial Dictionary:", stock)
print("Dictionary Keys:", list(stock.keys()))
print("Dictionary Values:", list(stock.values()))

print("\nInventory Records:")

for product_id, quantity in stock.items():
    print(product_id, quantity)

# IO01-E1 — Independent Experiment
warehouse_stock = {
    "WH003": 150,
    "WH001": 250,
    "WH004": 100,
    "WH002": 200
}

total_stock = 0

print(f"{'Initial Warehouse':<20}: {warehouse_stock}")
print(f"{'Warehouse Keys':<20}: {list(warehouse_stock.keys())}")
print(f"{'Warehouse Value':<20}: {list(warehouse_stock.values())}")

print(f"\n{'Warehouse Record':<20}:")

for warehouse_id, quantity in warehouse_stock.items():
    print(warehouse_id, quantity)
    total_stock += quantity

print(f"\n{'Total Stock':<20}: {total_stock}")

# IO02 & IO03 - Dictionary Order Modification

stock = {
    "P003": 30,
    "P001": 10,
    "P002": 20
}

print(f"{'Initial Dictionary':<25}: {stock}")

# Addition
stock["P004"] = 40

print(f"{'After Addition':<25}: {stock}")

# Update
stock["P001"] = 15

print(f"{'After Update':<25}: {stock}")

# Deletion
del stock["P003"]

print(f"{'After Deletion':<25}: {stock}")

# Reinsertion
stock["P003"] = 35

print(f"{'After Reinsertion':<25}: {stock}")

# Final Dictionary Order
print(f"{'Final Keys':<25}: {list(stock.keys())}")
print(f"{'Final Values':<25}: {list(stock.values())}")

# ==================================================
# IO04 - Insertion Order vs Sorting
# ==================================================

# IO04.1 - Sorting by Keys

stock = {
    "P003": 30,
    "P001": 10,
    "P004": 40,
    "P002": 20
}

print(f"{'Initial Dictionary':<25}: {stock}")
print(f"{'Insertion Order':<25}: {list(stock.keys())}")

# Ascending Order
ascending_keys = sorted(stock)

print(f"{'Ascending Keys':<25}: {ascending_keys}")

# Descending Order
descending_keys = sorted(stock, reverse=True)

print(f"{'Descending Keys':<25}: {descending_keys}")

# Original Dictionary Validation
print(f"{'Original Dictionary':<25}: {stock}")

# Data Type Validation
print(f"{'Original Data Type':<25}: {type(stock)}")
print(f"{'Sorted Data Type':<25}: {type(ascending_keys)}")# ==================================================
# IO04 - Insertion Order vs Sorting
# ==================================================

# IO04.1 - Sorting by Keys

stock = {
    "P003": 30,
    "P001": 10,
    "P004": 40,
    "P002": 20
}

print(f"{'Initial Dictionary':<25}: {stock}")
print(f"{'Insertion Order':<25}: {list(stock.keys())}")

# Ascending Order
ascending_keys = sorted(stock)

print(f"{'Ascending Keys':<25}: {ascending_keys}")

# Descending Order
descending_keys = sorted(stock, reverse=True)

print(f"{'Descending Keys':<25}: {descending_keys}")

# Ascending Order
ascending_value = sorted(stock.values())

print(f"{'Ascending Value':<25}: {ascending_value}")

# Original Dictionary Validation
print(f"{'Original Dictionary':<25}: {stock}")

# Data Type Validation
print(f"{'Original Data Type':<25}: {type(stock)}")
print(f"{'Sorted Data Type':<25}: {type(ascending_keys)}")

# Sorting by key Ascending
for product_id in sorted(stock):
    print(product_id, stock[product_id])

# Sorting by key Descending
for product_id in sorted(stock, reverse=True):
    print(list((product_id, stock[product_id])))

# Sorting by key use tuple()
for product_id in sorted(stock):
    print(tuple((product_id, stock[product_id])))

# IO04.2 — Sorting by Values
stock = {
    "P003": 15,
    "P001": 80,
    "P004": 25,
    "P002": 50
}

print(f"{'Initial Dictionary':<25}: {stock}")

# Original Values
original_value = list(stock.values())

print(f"{'Original Values':<25}: {original_value}")

# Original Values
ascending_values = sorted(stock.values())
ascending_values_list = sorted(list(stock.values()))
ascending_values_tuple = sorted(tuple(stock.values()))
descending_values = sorted(stock.values(), reverse=True)

print(f"{'Ascending Values':<25}: {ascending_values}")
print(f"{'Ascending Values List':<25}: {ascending_values_list}")
print(f"{'Ascending Values Tuple':<25}: {ascending_values_tuple}") # output tidak berpengaruh
print(f"{'Descending Values':<25}: {descending_values}")

# Sorting Keys Based on Values
ascending_keys = sorted(stock, key=stock.get)
# ascending = sorted(stock, key=stock.get()) # sintaks error
descending_keys = sorted(stock, key=stock.get, reverse=True)

print(f"{'Ascending Keys by Value':<25}: {ascending_keys}")
# print(f"{'Ascending by Value':<25}: {ascending}") # TypeError: get expected at least 1 argument, got 0
print(f"{'Descending Keys by Value':<25}: {descending_keys}")

# Inventory Report
print("\nInvnetory Report - Ascending:")

for product_id in ascending_keys:
    print(product_id, stock[product_id])

print("\nInventory report - Descending:")

for product_id in descending_keys:
    print(product_id, stock[product_id])

# Original Dictionary Validation
print(f"\n{'Original Dictionary':<25}: {stock}")

# Built-in function callable()
print(type(stock.get))
print(type(stock.get("P003"))) #'int' object is not callable

print(callable(stock.get))
print(callable(stock.get("P003"))) #not callable function

# Independent Coding Experiment
warehouse_stock = {
    "WH003": 150,
    "WH001": 250,
    "WH005": 175,
    "WH004": 100,
    "WH002": 200
}

total_stock = 0

print(f"{'Intial Dictionary':<25}: {warehouse_stock}")
# print(f"{'Intial Dictionary with Tuple':<25}: {tuple(warehouse_stock)}")

# Original Keys
warehouse_stock_keys = list(warehouse_stock.keys())

print(f"{'Original Keys':<25}: {warehouse_stock_keys}")

# Original Values
warehouse_stock_values = list(warehouse_stock.values())

print(f"{'Original Values':<25}: {warehouse_stock_values}")

# Ascending Values
ascending_values = sorted(warehouse_stock.values())

print(f"{'Ascending Values':<25}: {ascending_values}")

# Descending Values
descending_values = sorted(warehouse_stock.values(), reverse=True)

print(f"{'Descending Values':<25}: {descending_values}")

# Ascending Keys by Value
ascending_keys_value = sorted(warehouse_stock, key=warehouse_stock.get)

print(f"{'Ascending Keys by Value':<25}: {ascending_keys_value}")

# Descending Keys by Value
descending_keys_value = sorted(warehouse_stock, key=warehouse_stock.get, reverse=True)

print(f"{'Descending Keys by Value':<25}: {descending_keys_value}")

# Warehouse Report
print("\nWareouse Report - Ascending")
for warehouse_id in ascending_keys_value:
    print(warehouse_id, warehouse_stock[warehouse_id])

print("\nWarehouse Report - Descending")
for warehouse_id in descending_keys_value:
    print(warehouse_id, warehouse_stock[warehouse_id])

# Total Stock
print("\nTotal Stock Process")
for warehouse_id, quantity in warehouse_stock.items():
    total_stock += quantity
    # print(f"{warehouse_id, warehouse_stock[warehouse_id], total_stock}")
    print(f"{warehouse_id, warehouse_stock[warehouse_id]} {'Proses Penjumlahan'} {total_stock}")

print(f"\n{'Total stock':<25}: {total_stock}")
print(f"\n{'Original Dictionary':<25}: {warehouse_stock}")
for warehouse_id, quantity in warehouse_stock.items():
    print(warehouse_id, quantity)
    # print(warehouse_id, warehouse_stock[warehouse_id]) # Kurang efisien

# ==================================================
# IO05 - Integrated Inventory Practice
# IO05-FE01 - Inventory Stock Adjustment & Ranking
# ==================================================
stock = {
    "P004": 120,
    "P002": 75,
    "P005": 200,
    "P001": 45,
    "P003": 150
}

stock_adjs = stock.copy()
total_stock = 0
after_total_stock = 0

# Initial Inventory
print("== INITIAL INVENTORY ==")
print(f"{'Initial Dictionary':<25}: {stock}")
print(f"{'Original Keys':<25}: {list(stock.keys())}")
print(f"{'Original Values':<25}: {list(stock.values())}")
print(f"{'Intial Product Count':<25}: {len(stock)}")
# for product_id, quantity in stock.items():
for quantity in stock.values(): # Evaluasi Lebih efisien
    total_stock += quantity
print(f"{'Initial Total Stock':<25}: {total_stock}")

# Inventory Adjusment
print("\n== INVENTORY ADJUSMENT == ")
stock_adjs["P006"] = 90
print(f"{'After Addition':<25}: {stock_adjs}")
stock_adjs["P002"] = 110
print(f"{'After Update':<25}: {stock_adjs}")
del stock_adjs["P004"]
print(f"{'After Deletion':<25}: {stock_adjs}")
stock_adjs["P004"] = 135
print(f"{'After Reinsertion':<25}: {stock_adjs}")

# Final Insertion Order
print("\n== FINAL INSERTION ORDER ==")
print(f"{'Final Dictionary':<25}: {stock_adjs}")
print(f"{'Final Keys':<25}: {list(stock_adjs.keys())}")
print(f"{'Final Values':<25}: {list(stock_adjs.values())}")

# Sorting by Keys
print("\n== SORTING BY KEYS == ")
# ascending_key = sorted(stock_adjs.keys())
ascending_key = sorted(stock_adjs) # dari Evaluasi
print(f"{'Ascending Report':<20}: {ascending_key}")
# descending_key = sorted(stock_adjs.keys(), reverse=True)
descending_key = sorted(stock_adjs, reverse=True) # dari Evaluasi
print(f"{'Descending Report':<20}: {descending_key}")

# Sorting By Values
print("\n== SORTING BY VALUES == ")
ascending_byvalue = sorted(stock_adjs, key=stock_adjs.get)
print(f"{'Ascending Report':<20}: {ascending_byvalue}")
# ascending_v = sorted(stock_adjs.values())
ascending_v = [
    stock_adjs[product_id]
    for product_id in ascending_byvalue
] # Tambahan bentuk sintaks dalam bentuk looping dan mengambil value berdasarkan urutan key
print(f"{'Ascending Values':<20}: {ascending_v}")
descending_byvalue = sorted(stock_adjs, key=stock_adjs.get, reverse=True)
print(f"{'Descending Report':<20}: {descending_byvalue}")
descending_v = sorted(stock_adjs.values(), reverse=True)
print(f"{'Descending Value':<20}: {descending_v}")

# Inventory Summary
before = len(stock)
after = len(stock_adjs)
stock_difference = after - before
print("\n== INVENTORY SUMMARY == ")
print(f"{'Initial Total Stock':<20}: {list(stock.values())}=> {total_stock}")
# for product_id, quantity in stock_adjs.items():
for quantity in stock_adjs.values(): # Evaluasi Lebih Efisien
    after_total_stock += quantity

print(f"{'Final Total Stock':<20}: {list(stock_adjs.values())}=> {after_total_stock}")
print(f"{'Stock Difference':<20}: {after_total_stock} - {total_stock} = {after_total_stock - total_stock}")
# print(f"{'Final Product Count':<20}: {'Before:'} {len(stock)}|{'After:'} {len(stock_adjs)}|{'Stock Difference:'} {len(stock_adjs)-len(stock)}")
print(f"{'Final Product Count':<20}: {'Before:'} {before} | {'After:'} {after} | {'Stock Difference:'} {stock_difference}")


# Dictionary Validation
print("\n== DICTIONARY VALIDATION == ")
# # print(f"{'Original Dictionary':<25}: {sorted(stock)}") # Output product_id quantity tidak muncul
# # print(f"{'Inventory After Adjusment':<25}: {sorted(stock_adjs)}") # Output product_id quantity tidak muncul
# print("Original Dictionary")
# for product_id, quantity in sorted(stock.items()):
#     print(product_id, quantity)
# print("\nDictionary After Adjusment")
# # for product_id_2, quantity_2 in stock_adjs.items():
# #     print(product_id_2, quantity_2)
# for product_id in ascending_key:
#     print(product_id, stock_adjs[product_id]) # Sintaks ini lebih efektif
print(f"\n{'Original Dictionary':<23}{'Adjusted Dictionary'}")
# print("=" * 43)
# print(
#     f"{'=' * 19:<21}"
#     f"{'=' * 21:>22}"
# ) # Percobaan 1
print(f"{'=' * 19:<23}{'=' * 19}") # Output lebih rapih dan sejajar

for product_id in sorted(stock_adjs):
    original_quantity = stock.get(product_id, "-")
    adjusted_quantity = stock_adjs.get(product_id, "-")

    # original_id = product_id if product_id in stock else "-" # Conditional Expression
    # if-else biasa
    if product_id in stock:
        original = product_id
    else:
        original = '-' # gunakan sintaks if-else biasa agar code mudah di baca

    print(
        # f"{original_id:<8}{original_quantity:>9}"
        f"{original:<8}{original_quantity:>9}"
        f"{'':6}"
        f"{product_id:<8}{adjusted_quantity:>9}"
    )

#==================================================================================#
stock = {
    "P004": 120,
    "P002": 75,
    "P005": 200,
    "P001": 45,
    "P003": 150
}

stock_adjs = stock.copy()
total_stock = 0
after_total_stock = 0

# Initial Inventory
print("== INITIAL INVENTORY ==")
print(f"{'Initial Dictionary':<25}: {stock}")
print(f"{'Original Keys':<25}: {list(stock.keys())}")
print(f"{'Original Values':<25}: {list(stock.values())}")
print(f"{'Intial Product Count':<25}: {len(stock)}")
for quantity in stock.values():
    total_stock += quantity
print(f"{'Initial Total Stock':<25}: {total_stock}")

# Inventory Adjusment
print("\n== INVENTORY ADJUSMENT == ")
stock_adjs["P006"] = 90
print(f"{'After Addition':<25}: {stock_adjs}")
stock_adjs["P002"] = 110
print(f"{'After Update':<25}: {stock_adjs}")
del stock_adjs["P004"]
print(f"{'After Deletion':<25}: {stock_adjs}")
stock_adjs["P004"] = 135
print(f"{'After Reinsertion':<25}: {stock_adjs}")

# Final Insertion Order
print("\n== FINAL INSERTION ORDER ==")
print(f"{'Final Dictionary':<25}: {stock_adjs}")
print(f"{'Final Keys':<25}: {list(stock_adjs.keys())}")
print(f"{'Final Values':<25}: {list(stock_adjs.values())}")

# Sorting by Keys
print("\n== SORTING BY KEYS == ")
ascending_key = sorted(stock_adjs)
print(f"{'Ascending Report':<20}: {ascending_key}")
descending_key = sorted(stock_adjs, reverse=True)
print(f"{'Descending Report':<20}: {descending_key}")

# Sorting By Values
print("\n== SORTING BY VALUES == ")
ascending_byvalue = sorted(stock_adjs, key=stock_adjs.get)
print(f"{'Ascending Report':<20}: {ascending_byvalue}")
ascending_v = [
    stock_adjs[product_id]
    for product_id in ascending_byvalue
] 
print(f"{'Ascending Values':<20}: {ascending_v}")
descending_byvalue = sorted(stock_adjs, key=stock_adjs.get, reverse=True)
print(f"{'Descending Report':<20}: {descending_byvalue}")
descending_v = sorted(stock_adjs.values(), reverse=True)
print(f"{'Descending Value':<20}: {descending_v}")

# Inventory Summary
before = len(stock)
after = len(stock_adjs)
stock_difference = after - before
print("\n== INVENTORY SUMMARY == ")
print(f"{'Initial Total Stock':<20}: {list(stock.values())}=> {total_stock}")
for quantity in stock_adjs.values():
    after_total_stock += quantity

print(f"{'Final Total Stock':<20}: {list(stock_adjs.values())}=> {after_total_stock}")
print(f"{'Stock Difference':<20}: {after_total_stock} - {total_stock} = {after_total_stock - total_stock}")
print(f"{'Final Product Count':<20}: {'Before:'} {before} | {'After:'} {after} | {'Stock Difference:'} {stock_difference}")


# Dictionary Validation
print("\n== DICTIONARY VALIDATION == ")
print(f"\n{'Original Dictionary':<23}{'Adjusted Dictionary'}")
print(f"{'=' * 19:<23}{'=' * 19}")

for product_id in sorted(stock_adjs):
    original_quantity = stock.get(product_id, "-")
    adjusted_quantity = stock_adjs.get(product_id, "-")

    if product_id in stock:
        original = product_id
    else:
        original = '-'

    print(
        f"{original:<8}{original_quantity:>9}"
        f"{'':6}"
        f"{product_id:<8}{adjusted_quantity:>9}"
    )
#======================================================================================#