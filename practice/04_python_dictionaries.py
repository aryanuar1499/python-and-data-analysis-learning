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
hash_2 = hash(a)
hash_3 = hash(a)

print(hash_1)
print(hash_2)
print(hash_3)

print(hash_1 == hash_2)
print(hash_2 == hash_3)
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
hash_2 = hash(product_id)
hash_3 = hash(product_id)

print("Product ID:", product_id)
print("Data Type:", type(product_id))

print("Hash 1:", hash_1)
print("Hash 2:", hash_2)
print("Hash 3:", hash_3)

print("Hash Equality:", hash_1 == hash_2 == hash_3)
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