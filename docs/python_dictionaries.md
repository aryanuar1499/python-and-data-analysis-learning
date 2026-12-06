
# Python Dictionaries — Dokumentasi Pembelajaran

## 1. Pendahuluan

Dokumentasi ini mencatat perjalanan pembelajaran Python Dictionaries
secara bertahap, mulai dari konsep fundamental hingga penerapan
tingkat lanjut dalam analisis data.

Proses pembelajaran mengutamakan praktik coding, eksperimen mandiri,
pemecahan masalah, serta penerapan Python Dictionaries dalam berbagai
skenario analisis data.

Dokumentasi ini akan diperbarui secara berkala seiring dengan
perkembangan pembelajaran.

## 2. Tujuan Pembelajaran

- Memahami konsep dasar Python Dictionaries.
- Memahami karakteristik Dictionary dan hubungan antara key dan value.
- Memahami konsep Hashable dan Unhashable Objects.
- Memahami berbagai operasi dan manipulasi data pada Dictionary.
- Menerapkan Dictionary dalam berbagai kasus analisis data.
- Mengembangkan kemampuan menulis kode Python yang terstruktur
  dan mudah dipahami.
- Meningkatkan kemampuan berpikir analitis dan pemecahan masalah
  melalui eksperimen mandiri.
- Membangun fondasi Python yang kuat untuk pembelajaran Data Analysis.

## 3. Metode Pembelajaran

Proses pembelajaran menggunakan pendekatan Practice-First Learning,
yaitu metode pembelajaran yang mengutamakan praktik secara langsung
dan pemahaman teori melalui penerapan kode.

Tahapan pembelajaran meliputi:

1. Brief Theory — Penjelasan teori secara ringkas.
2. Worked Example — Pemberian contoh kode.
3. Hands-on Coding — Praktik coding secara langsung.
4. Independent Experimentation — Eksperimen dan pengembangan
   kode secara mandiri.
5. Exploration and Discussion — Eksplorasi serta diskusi mengenai
   sintaks dan konsep yang belum dipahami.
6. Code Review and Runtime Validation — Pemeriksaan kode dan
   validasi hasil eksekusi program.
7. Learning Documentation — Dokumentasi hasil pembelajaran.

Evaluasi dilakukan berdasarkan pemahaman konsep, kemampuan coding,
ketepatan hasil runtime, serta kemampuan menerapkan materi dalam
kasus analisis data.

Fokus utama pembelajaran adalah pemahaman praktis dan perkembangan
kompetensi secara berkelanjutan, tanpa evaluasi konseptual berulang
maupun remedial yang menghambat progres pembelajaran.

## 4. Roadmap Pembelajaran

### Master Roadmap — Python Dictionaries

| Level | Ruang Lingkup Pembelajaran | Status |
| --- | --- | --- |
| Level 1 | Fundamental (Lesson 01–05) | In Progress |
| Level 2 | Intermediate (Lesson 06–09) | Deferred |
| Level 3 | Advanced & Data Analysis (Lesson 10–12) | Deferred |

### Keterangan Status

- **Completed:** Pembelajaran dan dokumentasi telah selesai.
- **In Progress:** Sedang dalam proses pembelajaran atau dokumentasi.
- **Not Started:** Materi belum dipelajari.
- **Deferred:** Pembelajaran ditunda untuk sementara waktu.

---

### Level 1 — Fundamental (Dasar)

**Status: In Progress**

#### Lesson 01 — Pengenalan Python Dictionaries

- [x] 01.1 — Pengertian Python Dictionary
- [x] 01.2 — Karakteristik Dictionary
  - [x] 01.2.1 — Mutable
  - [x] 01.2.2 — Unique Keys
  - [x] 01.2.3 — Hashable Keys (95%)
    - [x] Hashable dan Unhashable Objects
    - [x] Hash Function
    - [x] Nested Tuple Hashability
    - [x] Hash Consistency
    - [x] Hubungan Equality dan Hash
    - [x] Hash Collision
    - [x] Hash Randomization
    - [x] PYTHONHASHSEED
    - [x] Exception Handling
    - [x] Dictionary Key Validity Analysis
    - [x] Single Key dan Composite Key
    - [x] Dictionary Key Overwriting
    - [x] Duplicate Detection
    - [x] Exact Duplicate Detection
    - [x] Conflicting Duplicate Detection
    - [x] Final Integrated Practice
    - [x] Final Code Review
    - [x] Final Runtime Validation
    - [x] GitHub Documentation
  - [x] 01.2.4 — Insertion Order
- [ ] 01.3 — Perbandingan List dan Dictionary

#### Lesson 02 — Membuat Dictionary (Creating Dictionaries)

- [ ] Belum Dipelajari

#### Lesson 03 — Mengakses Elemen Dictionary (Accessing Dictionary Elements)

- [ ] Belum Dipelajari

#### Lesson 04 — Menambahkan dan Memperbarui Elemen (Adding and Updating Elements)

- [ ] Belum Dipelajari

#### Lesson 05 — Menghapus Elemen Dictionary (Removing Dictionary Elements)

- [ ] Belum Dipelajari

---

### Level 2 — Intermediate (Menengah)

**Status: Deferred**

#### Lesson 06 — Dictionary Methods

- [ ] Belum Dipelajari

#### Lesson 07 — Iterasi Dictionary (Iterating Through Dictionaries)

- [ ] Belum Dipelajari

#### Lesson 08 — Nested Dictionaries

- [ ] Belum Dipelajari

#### Lesson 09 — Dictionary Comprehension

- [ ] Belum Dipelajari

---

### Level 3 — Advanced & Data Analysis (Lanjutan dan Analisis Data)

**Status: Deferred**

#### Lesson 10 — Referensi dan Penyalinan Dictionary (Dictionary References & Copying)

- [ ] Belum Dipelajari

#### Lesson 11 — Operasi Dictionary dan Praktik Terbaik (Dictionary Operations & Best Practices)

- [ ] Belum Dipelajari

#### Lesson 12 — Penerapan Dictionary dalam Analisis Data (Dictionaries for Data Analysis)

- [ ] Belum Dipelajari

---

### Keputusan Ruang Lingkup Pembelajaran

**Tanggal Dokumentasi: 2 Desember 2026**

Prioritas pembelajaran saat ini adalah menyelesaikan seluruh
materi Level 1 — Fundamental sebelum melanjutkan ke materi
fundamental Python lainnya.

Pembelajaran Level 2 — Intermediate dan Level 3 — Advanced
& Data Analysis ditunda untuk sementara waktu, tetapi tetap
menjadi bagian dari roadmap pembelajaran Python Dictionaries
jangka panjang.

Pembelajaran akan dilanjutkan pada tahap yang sesuai tanpa
menghapus materi yang telah diselesaikan maupun riwayat
pembelajaran sebelumnya.

## 5. File Praktik

Seluruh kode praktik, latihan, eksperimen, dan runtime validation
Python Dictionaries disimpan dalam file berikut:

[`practice/04_python_dictionaries.py`](../practice/04_python_dictionaries.py)

File tersebut mencakup:

- Praktik konsep dasar Python Dictionaries.
- Eksperimen karakteristik Dictionary.
- Latihan dan evaluasi pembelajaran.
- Runtime Validation.
- Eksperimen mandiri.
- Penerapan Dictionary dalam analisis data.


## 6. Dokumentasi Materi Pembelajaran

### Lesson 01 — Pengenalan Python Dictionaries

#### 01.1 — Pengertian Python Dictionary

Dictionary merupakan salah satu struktur data bawaan Python
yang digunakan untuk menyimpan data dalam bentuk pasangan
key dan value (key-value pairs).

Setiap key berfungsi sebagai pengenal untuk mengakses value
yang berhubungan dengan key tersebut.

##### Struktur Dasar

```python
dictionary_name = {
    key_1: value_1,
    key_2: value_2,
    key_3: value_3
}
```

##### Contoh Penerapan

```python
inventory = {
    "P001": 100,
    "P002": 75,
    "P003": 50
}

print(inventory["P001"])
```

Output:

```text
100
```

Keterangan:

| Komponen | Keterangan |
| --- | --- |
| `inventory` | Nama variabel Dictionary |
| `"P001"` | Key atau identitas produk |
| `100` | Value atau jumlah persediaan |
| `inventory["P001"]` | Mengakses value berdasarkan key |

##### Karakteristik Dasar

Dictionary memiliki beberapa karakteristik utama:

- Menyimpan data dalam bentuk key-value pairs.
- Mengakses value berdasarkan key.
- Bersifat mutable.
- Setiap key bersifat unik.
- Key harus berupa objek yang hashable.
- Mempertahankan urutan penambahan elemen (insertion order).

##### Akses Berdasarkan Key

Berbeda dengan List yang umumnya diakses menggunakan
positional index, Dictionary diakses menggunakan key.

```python
inventory = {
    "P001": 100,
    "P002": 75
}

print(inventory["P001"])
```

Output:

```text
100
```

Apabila key yang digunakan tidak tersedia dalam Dictionary,
Python akan menghasilkan KeyError.

```python
print(inventory[0])
```

Output:

```text
KeyError: 0
```

Integer dapat digunakan sebagai key pada Dictionary.
Namun, pada contoh tersebut, key dengan nilai 0 tidak tersedia.

##### Penerapan dalam Analisis Data

Dictionary dapat digunakan untuk berbagai kebutuhan
pengolahan dan analisis data, antara lain:

- Menyimpan data persediaan berdasarkan Product ID.
- Memetakan Product ID dengan nama produk.
- Menyimpan hasil agregasi data.
- Mengelompokkan data berdasarkan kategori.
- Menghitung frekuensi kemunculan data.
- Menyimpan hasil perhitungan statistik.
- Melakukan pencarian data berdasarkan identitas tertentu.

##### Kesimpulan Pembelajaran

Dictionary merupakan struktur data berbasis mapping yang
menghubungkan key dengan value.

Penggunaan Dictionary memungkinkan data diakses berdasarkan
identitas tertentu tanpa bergantung pada posisi elemen.

Pemahaman mengenai key-value pairs menjadi fondasi penting
sebelum mempelajari karakteristik, operasi, dan penerapan
Dictionary dalam analisis data.

**Status: Completed**

#### 01.2 — Karakteristik Dictionary

Python Dictionary memiliki beberapa karakteristik utama
yang menentukan cara data disimpan, diakses, dan dimodifikasi.

##### 01.2.1 — Mutable

Dictionary merupakan struktur data yang bersifat mutable,
artinya isi dari objek Dictionary dapat diubah setelah
objek tersebut dibuat.

Perubahan dapat dilakukan tanpa harus membuat objek
Dictionary baru.

Operasi yang dapat dilakukan meliputi:

- Menambahkan key-value pair baru.
- Mengubah value dari key yang sudah tersedia.
- Menghapus key-value pair.
- Menghapus seluruh isi Dictionary.

###### A. Mengubah Value

```python
inventory = {
    "P001": 100,
    "P002": 75
}

inventory["P001"] = 120

print(inventory)
```

Output:

```text
{'P001': 120, 'P002': 75}
```

Value dari key P001 berubah dari 100 menjadi 120,
sedangkan key lainnya tidak mengalami perubahan.

###### B. Menambahkan Key-Value Pair

```python
inventory["P003"] = 50

print(inventory)
```

Output:

```text
{'P001': 120, 'P002': 75, 'P003': 50}
```

Apabila key belum tersedia, assignment akan menambahkan
key-value pair baru ke dalam Dictionary.

###### C. Menghapus Key-Value Pair

```python
del inventory["P002"]

print(inventory)
```

Output:

```text
{'P001': 120, 'P003': 50}
```

Key P002 beserta value yang terkait dihapus dari Dictionary.

###### D. Object Identity dan In-Place Mutation

Perubahan isi Dictionary tidak mengubah identitas objek
selama perubahan dilakukan terhadap objek yang sama.

Fungsi bawaan id() dapat digunakan untuk memperoleh
identitas suatu objek selama objek tersebut masih ada.

```python
inventory = {
    "P001": 100,
    "P002": 75
}

id_before = id(inventory)

inventory["P001"] = 120
inventory["P003"] = 50

id_after = id(inventory)

print(f"Before ID : {id_before}")
print(f"After ID  : {id_after}")
print(f"Same ID   : {id_before == id_after}")
print(f"Inventory : {inventory}")
```

Hasil yang diharapkan:

```text
Same ID   : True
Inventory : {'P001': 120, 'P002': 75, 'P003': 50}
```

Nilai numerik Object ID dapat berbeda pada setiap
proses eksekusi Python.

Hasil True menunjukkan bahwa perubahan isi Dictionary
dilakukan terhadap objek yang sama.

Proses tersebut disebut in-place mutation.

###### E. Mutable vs Immutable

| Data Type | Mutability |
| --- | --- |
| Integer (int) | Immutable |
| Float (float) | Immutable |
| String (str) | Immutable |
| Boolean (bool) | Immutable |
| Tuple (tuple) | Immutable |
| List (list) | Mutable |
| Dictionary (dict) | Mutable |
| Set (set) | Mutable |
| Frozenset (frozenset) | Immutable |

Tuple bersifat immutable, tetapi objek mutable yang
tersimpan di dalam Tuple masih dapat mengalami perubahan.

Mutability dan Hashability merupakan dua konsep yang
berhubungan, tetapi tidak sepenuhnya identik.

###### F. Penerapan dalam Analisis Data

Karakteristik mutable memungkinkan Dictionary digunakan
dalam berbagai kebutuhan pengolahan data, seperti:

- Memperbarui jumlah persediaan.
- Menambahkan data produk baru.
- Memperbarui informasi transaksi.
- Menghapus data yang tidak diperlukan.
- Memperbarui hasil agregasi.
- Menyimpan hasil perhitungan secara bertahap.

###### Kesimpulan Pembelajaran

Dictionary merupakan struktur data mutable yang
memungkinkan perubahan isi tanpa harus membuat objek baru.

Operasi penambahan, perubahan, dan penghapusan elemen
dapat dilakukan secara langsung terhadap objek Dictionary.

Perubahan isi Dictionary tidak selalu berarti perubahan
identitas objek.

Karakteristik tersebut menjadikan Dictionary sebagai
struktur data yang fleksibel untuk berbagai kebutuhan
pengolahan dan analisis data.

**Status: Completed**


##### 01.2.2 — Unique Keys

Setiap key dalam Python Dictionary harus bersifat unik.

Dictionary tidak dapat menyimpan beberapa key yang dianggap
sama sebagai key yang terpisah dalam satu objek Dictionary.

Apabila key yang sama digunakan lebih dari satu kali,
value terakhir akan menggantikan value sebelumnya.

Proses tersebut dikenal sebagai value overwriting.

###### A. Duplicate Keys

```python
inventory = {
    "P001": 100,
    "P002": 75,
    "P003": 50,
    "P002": 90
}

print(inventory)
print(len(inventory))
```

Output:

```text
{'P001': 100, 'P002': 90, 'P003': 50}
3
```

Meskipun terdapat empat deklarasi key-value pair,
Dictionary hanya menyimpan tiga key yang unik.

Value sebelumnya pada key P002, yaitu 75,
digantikan oleh value terakhir, yaitu 90.

###### B. Duplicate Values

Berbeda dengan key, value dalam Dictionary tidak
harus bersifat unik.

Beberapa key yang berbeda dapat memiliki value yang sama.

```python
inventory = {
    "P001": 100,
    "P002": 100,
    "P003": 100
}

print(inventory)
print(len(inventory))
```

Output:

```text
{'P001': 100, 'P002': 100, 'P003': 100}
3
```

Ketiga key tetap tersimpan karena memiliki identitas
yang berbeda, meskipun seluruh value memiliki nilai sama.

###### C. Key Overwriting

Assignment terhadap key yang sudah tersedia akan
memperbarui value tanpa menambahkan key baru.

```python
inventory = {
    "P001": 100,
    "P002": 75
}

inventory["P002"] = 120

print(inventory)
print(len(inventory))
```

Output:

```text
{'P001': 100, 'P002': 120}
2
```

Jumlah key tidak berubah karena operasi tersebut
memperbarui value dari key yang sudah tersedia.

###### D. Penambahan Unique Key

Apabila assignment menggunakan key yang belum tersedia,
Dictionary akan menambahkan key-value pair baru.

```python
inventory = {
    "P001": 100,
    "P002": 75
}

inventory["P003"] = 50

print(inventory)
print(len(inventory))
```

Output:

```text
{'P001': 100, 'P002': 75, 'P003': 50}
3
```

Jumlah key meningkat karena P003 merupakan key baru.

###### E. Key Equality

Keunikan key tidak hanya ditentukan oleh perbedaan
tipe data, tetapi juga oleh hubungan equality dan hash.

Objek yang memiliki nilai setara dan hash yang sama
dapat dianggap sebagai key yang sama.

```python
data = {
    1: "Integer",
    1.0: "Float",
    True: "Boolean"
}

print(data)
print(len(data))
```

Output:

```text
{1: 'Boolean'}
1
```

Hal tersebut terjadi karena:

```python
print(1 == 1.0 == True)
print(hash(1) == hash(1.0) == hash(True))
```

Output:

```text
True
True
```

Ketiga objek tersebut dianggap sebagai key yang sama
meskipun memiliki tipe data yang berbeda.

Dictionary mempertahankan key pertama dan memperbarui
value berdasarkan assignment terakhir.

Hubungan antara equality dan hash dibahas lebih lanjut
pada materi Hashable Keys.

###### F. Ringkasan Perilaku Dictionary

| Kondisi | Perilaku Dictionary |
| --- | --- |
| Key baru | Menambahkan key-value pair |
| Key yang sudah tersedia | Memperbarui value |
| Key duplikat | Value terakhir menggantikan value sebelumnya |
| Value duplikat | Diperbolehkan |
| Key setara dengan hash yang sama | Dianggap sebagai key yang sama |
| Hash sama tetapi key tidak setara | Dapat disimpan sebagai key berbeda |

###### G. Penerapan dalam Analisis Data

Karakteristik Unique Keys memiliki peran penting dalam
pengolahan dan analisis data, antara lain:

- Menyimpan data berdasarkan identitas unik.
- Memetakan Product ID dengan informasi produk.
- Memperbarui data persediaan.
- Mengidentifikasi duplicate records.
- Menghindari kehilangan data akibat key overwriting.
- Menentukan struktur Single Key dan Composite Key.
- Mendukung proses Data Cleaning dan Data Validation.

Pemilihan key harus mempertimbangkan struktur data,
unit of observation, dan kebutuhan analisis.

Sebagai contoh, Product ID belum tentu cukup untuk
mengidentifikasi data persediaan apabila satu produk
tersimpan pada beberapa warehouse.

Dalam kondisi tersebut, kombinasi Warehouse ID dan
Product ID dapat digunakan sebagai Composite Key.

Pembahasan implementasi tersebut didokumentasikan
lebih lanjut pada bagian Implementasi Praktis.

###### Kesimpulan Pembelajaran

Python Dictionary hanya menyimpan key yang unik,
tetapi memperbolehkan value yang sama.

Penggunaan key yang sudah tersedia akan memperbarui
value sebelumnya tanpa meningkatkan jumlah key.

Keunikan key juga berkaitan dengan konsep equality
dan hash, bukan hanya perbedaan tipe data.

Pemilihan key yang tepat merupakan bagian penting
dalam menjaga integritas data dan menghindari
kehilangan informasi akibat value overwriting.

**Status: Completed**


##### 01.2.3 — Hashable Keys

Setiap key dalam Python Dictionary harus berupa objek
yang bersifat hashable.

Objek hashable merupakan objek yang memiliki nilai hash
yang tidak berubah selama masa hidup objek tersebut
dan dapat dibandingkan dengan objek lainnya.

Apabila dua objek dianggap setara, keduanya harus
memiliki nilai hash yang sama.

Python Dictionary menggunakan mekanisme hashing untuk
mendukung penyimpanan dan pencarian key secara efisien.

###### A. Hash Function

Python menyediakan fungsi bawaan hash() untuk memperoleh
nilai hash dari suatu objek yang hashable.

Sintaks:

```python
hash(object)
```

Contoh:

```python
product_id = "P001"

print(hash(product_id))
print(hash(product_id))
print(hash(product_id))
```

Ketiga pemanggilan fungsi hash() menghasilkan nilai
yang sama dalam satu proses eksekusi Python.

Nilai numerik hash untuk String dapat berbeda ketika
program dijalankan kembali pada proses Python yang berbeda.

###### B. Hashable dan Unhashable Objects

Tidak semua objek Python dapat digunakan sebagai
Dictionary Key.

| Data Type | Mutability | Hashability |
| --- | --- | --- |
| Integer (int) | Immutable | Hashable |
| Float (float) | Immutable | Hashable |
| String (str) | Immutable | Hashable |
| Boolean (bool) | Immutable | Hashable |
| Tuple (tuple) | Immutable | Conditional |
| List (list) | Mutable | Unhashable |
| Dictionary (dict) | Mutable | Unhashable |
| Set (set) | Mutable | Unhashable |
| Frozenset (frozenset) | Immutable | Hashable |

Tuple hanya bersifat hashable apabila seluruh elemen
yang terdapat di dalamnya juga bersifat hashable.

Mutability dan Hashability merupakan konsep yang
berhubungan, tetapi tidak sepenuhnya identik.

Contoh objek hashable:

```python
print(hash(100))
print(hash("P001"))
print(hash(("WH001", "P001")))
```

Contoh objek unhashable:

```python
print(hash(["WH001", "P001"]))
```

Output:

```text
TypeError: unhashable type: 'list'
```

Objek yang tidak hashable tidak dapat digunakan
sebagai Dictionary Key.

###### C. Nested Tuple Hashability

Tuple merupakan struktur data immutable.

Namun, sifat immutable pada Tuple tidak secara otomatis
menjamin bahwa Tuple tersebut bersifat hashable.

```python
tuple_a = (10, 20, 30)
tuple_b = (10, 20, (30, 40))
tuple_c = (10, 20, [30, 40])

print(hash(tuple_a))
print(hash(tuple_b))
print(hash(tuple_c))
```

Hasil:

| Object | Hashability | Keterangan |
| --- | --- | --- |
| tuple_a | Hashable | Seluruh elemen hashable |
| tuple_b | Hashable | Nested Tuple berisi elemen hashable |
| tuple_c | Unhashable | Mengandung List |

Pemanggilan hash(tuple_c) menghasilkan:

```text
TypeError: unhashable type: 'list'
```

Meskipun Tuple tidak dapat mengalami perubahan struktur
secara langsung, objek mutable di dalamnya masih dapat
mengalami perubahan.

```python
product = ("P001", 100, [10, 20])

product[2].append(30)

print(product)
```

Output:

```text
('P001', 100, [10, 20, 30])
```

Struktur Tuple tetap memiliki tiga elemen, tetapi isi
List yang tersimpan di dalamnya mengalami perubahan.

###### D. Hash Consistency

Hash Consistency merupakan kondisi ketika nilai hash
suatu objek hashable tetap konsisten selama masa hidup
objek tersebut.

```python
product_id = "P001"

hash_a = hash(product_id)
hash_b = hash(product_id)
hash_c = hash(product_id)

print(hash_a == hash_b == hash_c)
```

Output:

```text
True
```

Konsistensi nilai hash merupakan salah satu persyaratan
penting dalam mekanisme penyimpanan dan pencarian
Dictionary Key.

###### E. Equality, Identity, dan Hash

Equality, Identity, dan Hash merupakan tiga konsep
yang memiliki fungsi berbeda.

| Konsep | Sintaks | Fungsi |
| --- | --- | --- |
| Equality | a == b | Membandingkan kesetaraan objek |
| Identity | a is b | Memeriksa apakah objeknya sama |
| Object Identity | id(a) | Memperoleh identitas objek |
| Hash | hash(a) | Memperoleh nilai hash objek |

Contoh:

```python
product_a = "".join(["P", "001"])
product_b = "".join(["P", "001"])

print(product_a == product_b)
print(product_a is product_b)
print(hash(product_a) == hash(product_b))
```

Hasil yang diharapkan pada CPython:

```text
True
False
True
```

Kedua objek memiliki nilai yang setara dan hash yang
sama, meskipun dapat memiliki identitas objek berbeda.

Identitas String dapat dipengaruhi oleh implementasi
Python dan mekanisme String Interning.

Prinsip utama hubungan Equality dan Hash:

- Objek hashable yang setara harus memiliki hash yang sama.
- Objek dengan hash yang sama belum tentu setara.
- Objek yang setara tidak harus memiliki identitas yang sama.

###### F. Hash Collision

Hash Collision merupakan kondisi ketika dua objek
yang tidak setara menghasilkan nilai hash yang sama.

Contoh pada CPython:

```python
value_a = -1
value_b = -2

print(value_a == value_b)
print(hash(value_a))
print(hash(value_b))
print(hash(value_a) == hash(value_b))
```

Output:

```text
False
-2
-2
True
```

Meskipun kedua objek menghasilkan hash yang sama,
keduanya memiliki nilai yang berbeda.

Dictionary tetap dapat menyimpan kedua objek tersebut
sebagai key yang berbeda.

```python
data = {
    -1: "Product A",
    -2: "Product B"
}

print(data)
print(len(data))
```

Output:

```text
{-1: 'Product A', -2: 'Product B'}
2
```

Hash Collision tidak secara otomatis menyebabkan
value overwriting karena Dictionary juga memeriksa
kesetaraan key.

###### G. Pigeonhole Principle

Kemungkinan terjadinya Hash Collision dapat dijelaskan
menggunakan prinsip matematika Pigeonhole Principle.

Apabila jumlah objek lebih besar daripada jumlah
kemungkinan nilai hash yang tersedia, setidaknya
terdapat dua objek yang menghasilkan hash yang sama.

Contoh:

- Jumlah objek: 100
- Jumlah kemungkinan nilai hash: 80
- Kesimpulan: Hash Collision pasti terjadi.

Hash Collision juga dapat terjadi meskipun jumlah
objek lebih kecil daripada jumlah kemungkinan hash.

Oleh karena itu, nilai hash tidak dapat dianggap
sebagai pengenal unik yang selalu bebas dari collision.

###### H. Hash Randomization

Python menerapkan Hash Randomization pada tipe data
tertentu, seperti String dan Bytes.

Mekanisme tersebut menyebabkan nilai hash dapat
berbeda antara proses eksekusi Python yang berbeda.

Contoh:

```python
product_id = "P001"

print(hash(product_id))
```

Apabila program dijalankan beberapa kali melalui
proses Python yang berbeda, nilai hash dapat berubah.

Namun, dalam satu proses Python, nilai hash dari
String yang sama tetap konsisten.

Hash Randomization membantu meningkatkan keamanan
terhadap serangan yang memanfaatkan Hash Collision
secara sengaja.

###### I. PYTHONHASHSEED

PYTHONHASHSEED merupakan environment variable yang
dapat digunakan untuk mengontrol seed pada mekanisme
Hash Randomization Python.

Contoh penggunaan melalui Git Bash:

```bash
PYTHONHASHSEED=42 python -c "print(hash('P001'))"
PYTHONHASHSEED=42 python -c "print(hash('P001'))"
```

Kedua proses diharapkan menghasilkan nilai hash
yang sama pada lingkungan Python yang sama.

Eksperimen menggunakan seed berbeda:

```bash
PYTHONHASHSEED=42 python -c "print(hash('P001'))"
PYTHONHASHSEED=100 python -c "print(hash('P001'))"
```

Penggunaan seed berbeda dapat menghasilkan nilai
hash yang berbeda.

| Kondisi | Perilaku Hash String |
| --- | --- |
| Objek setara dalam satu proses | Hash sama |
| Proses berbeda dengan seed acak | Hash dapat berbeda |
| Proses berbeda dengan seed tetap | Hash konsisten pada lingkungan yang sama |
| Proses berbeda dengan seed berbeda | Hash dapat berbeda |

Perubahan hash seed tidak mengubah nilai asli objek
maupun hasil Equality dari objek String tersebut.

```python
product_a = "P001"
product_b = "P001"

print(product_a == product_b)
```

Output:

```text
True
```

###### J. Python Hash Information

Informasi mengenai konfigurasi hashing pada lingkungan
Python dapat diperoleh menggunakan modul sys.

```python
import sys

print(sys.hash_info)
```

Berdasarkan runtime experiment yang telah dilakukan,
lingkungan Python yang digunakan memiliki konfigurasi:

| Parameter | Value |
| --- | --- |
| Algorithm | siphash13 |
| Width | 64 bit |
| Hash Bits | 64 bit |
| Seed Bits | 128 bit |
| Modulus | 2305843009213693951 |

Nilai modulus tersebut setara dengan:

```python
2**61 - 1
```

Konfigurasi hashing dapat berbeda berdasarkan versi,
implementasi, dan arsitektur Python yang digunakan.

###### K. Exception Handling untuk Hashability

Exception Handling dapat digunakan untuk memeriksa
apakah suatu objek bersifat hashable.

```python
candidate_key = ["WH001", "P001"]

try:
    hash(candidate_key)
    print("Hashable")
except TypeError:
    print("Unhashable")
```

Output:

```text
Unhashable
```

Penggunaan try-except memungkinkan program menangani
TypeError tanpa menghentikan seluruh proses eksekusi.

Pendekatan tersebut dapat diterapkan dalam proses
validasi sejumlah kandidat Dictionary Key.

Namun, keberhasilan fungsi hash() tidak secara otomatis
menjamin bahwa suatu objek sesuai dengan kebutuhan
bisnis atau struktur dataset.

###### L. Penerapan dalam Analisis Data

Pemahaman Hashable Keys dapat diterapkan dalam
berbagai kebutuhan analisis data, antara lain:

- Dictionary Key Validation.
- Data Mapping.
- Data Integrity.
- Single Key dan Composite Key.
- Duplicate Detection.
- Data Cleaning.
- Data Aggregation.
- Inventory Data Analysis.

Contoh Composite Key:

```python
inventory = {
    ("WH001", "P001"): 120,
    ("WH001", "P002"): 85,
    ("WH002", "P001"): 75,
    ("WH002", "P002"): 40
}

print(inventory[("WH001", "P001")])
```

Output:

```text
120
```

Kombinasi Warehouse ID dan Product ID digunakan
sebagai key untuk membedakan persediaan produk
pada warehouse yang berbeda.

Penggunaan Composite Key harus disesuaikan dengan
unit of observation dan kebutuhan analisis data.

###### M. Batasan Penggunaan Hash

Nilai yang dihasilkan oleh fungsi bawaan hash()
tidak disarankan untuk digunakan sebagai:

- Permanent Database ID.
- Persistent Product ID.
- Pengenal unik lintas proses Python.
- Cryptographic Hash.
- Mekanisme verifikasi integritas file.

Hal tersebut disebabkan oleh kemungkinan Hash Collision,
Hash Randomization, dan perbedaan lingkungan Python.

###### Kesimpulan Pembelajaran

Dictionary Key harus berupa objek yang hashable.

Hashability tidak hanya ditentukan oleh sifat immutable,
tetapi juga oleh kemampuan objek mempertahankan nilai
hash yang konsisten dan memenuhi hubungan Equality
dengan Hash.

Hash Collision dapat terjadi ketika dua objek yang
tidak setara menghasilkan nilai hash yang sama.

Hash Randomization dapat menyebabkan perubahan nilai
hash String antara proses Python yang berbeda tanpa
mengubah nilai asli objek maupun hasil Equality.

Pemilihan Dictionary Key harus mempertimbangkan
validitas teknis, keunikan data, unit of observation,
dan kebutuhan analisis.

Pemahaman mengenai Hashable Keys menjadi fondasi
penting dalam penerapan Dictionary untuk pengolahan,
validasi, dan analisis data.

**Status Pembelajaran: Completed**

**Status Dokumentasi dan Publikasi GitHub: In Progress**

## Lesson 01.2.4 — Insertion Order

**Periode Pembelajaran:** 2–5 Desember 2026  
**Tanggal Dokumentasi:** 6 Desember 2026  
**File Praktik:** `practice/04_python_dictionaries.py`  
**Status Pembelajaran:** Completed  
**Final Integrated Practice:** 96/100

### Tujuan Pembelajaran

- Memahami konsep insertion order pada dictionary.
- Memahami pengaruh penambahan, pembaruan, penghapusan, dan penyisipan kembali key.
- Membedakan insertion order dengan sorting order.
- Mengurutkan key dan value secara ascending dan descending.
- Mempertahankan integritas data awal selama proses inventory adjustment.
- Menerapkan operasi dictionary dalam analisis inventory.

### IO01 — Dictionary Insertion Order

Python dictionary mempertahankan urutan penyisipan key (insertion order) sebagai jaminan resmi bahasa Python sejak versi 3.7.

Iterasi dictionary mengikuti urutan ketika key dimasukkan, bukan berdasarkan pengurutan otomatis.

**Konsep yang dipelajari:**

- Dictionary insertion order.
- Iterasi menggunakan `keys()`, `values()`, dan `items()`.
- Inisialisasi accumulator.
- Agregasi jumlah stok inventory.

**Hasil Independent Exercise:**

| Metric | Hasil |
|---|---:|
| Warehouse Count | 4 |
| Total Stock | 700 |
| Nilai Evaluasi | 94.29/100 |

**Catatan Pembelajaran:** Accumulator harus diinisialisasi sebelum loop agar nilainya tidak diatur ulang pada setiap iterasi.

### IO02 — Addition and Update

Penambahan key baru akan menempatkan key tersebut pada posisi terakhir dictionary.

Pembaruan value pada key yang sudah tersedia tidak mengubah posisi key tersebut dalam insertion order.

### IO03 — Deletion and Reinsertion

Penghapusan key akan menghilangkan pasangan key-value dari dictionary.

Apabila key yang telah dihapus dimasukkan kembali, key tersebut akan menempati posisi terakhir dalam insertion order saat ini.

**Hasil Final Runtime Validation:**

| Product ID | Quantity |
|---|---:|
| P001 | 15 |
| P002 | 20 |
| P004 | 40 |
| P003 | 35 |

**Nilai Runtime Evaluation IO02–IO03:** 100/100.

### IO04 — Insertion Order vs Sorting

Insertion order merupakan urutan berdasarkan waktu penyisipan key ke dalam dictionary.

Sorting order merupakan urutan yang dibentuk secara eksplisit berdasarkan kriteria tertentu, seperti key atau value.

#### IO04.1 — Sorting by Keys

Fungsi `sorted()` menghasilkan list baru yang telah diurutkan tanpa mengubah dictionary asli.

Operasi sorting yang dipelajari:

- `sorted(stock)`
- `sorted(stock.keys())`
- `sorted(stock, reverse=True)`

**Nilai Runtime Evaluation:** 100/100.

#### IO04.2 — Sorting by Values

Key pada dictionary dapat diurutkan berdasarkan value yang terkait dengan masing-masing key menggunakan parameter `key` pada fungsi `sorted()`.

Operasi sorting yang dipelajari:

- `sorted(stock.values())`
- `sorted(stock, key=stock.get)`
- `sorted(stock, key=stock.get, reverse=True)`

**Perbedaan penting:**

- `stock.get` memberikan referensi method yang dapat dipanggil (callable).
- `stock.get()` mencoba menjalankan method tanpa memberikan argument key yang diperlukan sehingga menghasilkan `TypeError`.
- `stock.get("P001")` mengembalikan value yang terkait dengan key tersebut, bukan referensi method.

**Hasil Independent Warehouse Exercise:**

| Metric | Hasil |
|---|---:|
| Warehouse Count | 5 |
| Total Stock | 875 |
| Nilai Evaluasi | 100/100 |

### IO05 — Final Integrated Inventory Practice

Praktik akhir mengintegrasikan berbagai konsep yang telah dipelajari, meliputi operasi dictionary, insertion order, sorting, agregasi stok, pemeliharaan integritas data, dan penyusunan laporan inventory.

#### Initial Inventory

| Product ID | Quantity |
|---|---:|
| P004 | 120 |
| P002 | 75 |
| P005 | 200 |
| P001 | 45 |
| P003 | 150 |
| **Total** | **590** |

#### Inventory Adjustment

| Operasi | Product ID | Stock Movement | Running Total |
|---|---|---:|---:|
| Initial Stock | — | — | 590 |
| Addition | P006 | +90 | 680 |
| Update | P002 | +35 | 715 |
| Deletion | P004 | -120 | 595 |
| Reinsertion | P004 | +135 | 730 |

#### Final Insertion Order

| Product ID | Quantity |
|---|---:|
| P002 | 110 |
| P005 | 200 |
| P001 | 45 |
| P003 | 150 |
| P006 | 90 |
| P004 | 135 |
| **Total** | **730** |

#### Final Inventory Summary

| Metric | Initial | Final | Difference |
|---|---:|---:|---:|
| Product Count | 5 | 6 | +1 |
| Total Stock | 590 | 730 | +140 |

- Persentase pertumbuhan stok: 23,73%.
- Persentase pertumbuhan jumlah produk: 20%.

Hasil praktik menunjukkan bahwa seluruh operasi inventory adjustment menghasilkan perubahan stok dan insertion order yang sesuai dengan perhitungan matematis.

### Code Review and Optimization

Implementasi kode secara mandiri berhasil mempertahankan dictionary asli dengan menggunakan method `copy()`.

Berdasarkan hasil code review, terdapat beberapa peluang peningkatan efektivitas dan efisiensi kode:

- Menggunakan `values()` apabila proses iterasi hanya membutuhkan value.
- Menggunakan built-in function `sum()` sebagai alternatif accumulator manual.
- Menghindari operasi sorting berulang yang tidak diperlukan.
- Mengambil value berdasarkan key yang telah diurutkan sebelumnya.
- Menggunakan nama variable yang konsisten dan deskriptif.
- Membedakan penamaan Stock Difference dengan Product Count Difference.
- Menampilkan pasangan key-value secara bersamaan dalam laporan hasil sorting.

Implementasi awal telah menghasilkan perhitungan inventory dan pengurutan data yang benar. Namun, laporan sorting belum sepenuhnya menampilkan pasangan key-value sesuai dengan instruksi praktik.

### Additional Practical Knowledge

#### 1. Shallow Copy and Data Preservation

Method `copy()` digunakan untuk membuat dictionary object baru sehingga proses perubahan data dapat dilakukan tanpa memodifikasi dictionary asli pada dataset ini.

Implementasi:

`stock_adjs = stock.copy()`

Method tersebut menghasilkan shallow copy.

Karena seluruh value dalam dataset inventory menggunakan tipe data integer yang bersifat immutable, shallow copy sudah mencukupi untuk mempertahankan integritas data awal selama proses inventory adjustment.

#### 2. Side-by-Side Dictionary Comparison

Pengembangan tambahan dilakukan untuk menampilkan dictionary awal dan dictionary hasil adjustment secara berdampingan.

Implementasi menggunakan:

- Single loop.
- Dictionary lookup.
- Method `get()`.
- Membership operator.
- Conditional expression.
- F-string alignment.
- String multiplication.
- Implicit string concatenation.

Pendekatan ini memungkinkan perbandingan quantity berdasarkan Product ID yang sama sehingga laporan lebih mudah dibaca dan dianalisis.

**Hasil Side-by-Side Comparison:**

| Original ID | Original Quantity | Adjusted ID | Adjusted Quantity |
|---|---:|---|---:|
| P001 | 45 | P001 | 45 |
| P002 | 75 | P002 | 110 |
| P003 | 150 | P003 | 150 |
| P004 | 120 | P004 | 135 |
| P005 | 200 | P005 | 200 |
| — | — | P006 | 90 |

Method `get()` digunakan untuk memberikan default value apabila key yang dicari tidak tersedia dalam dictionary.

**Keterbatasan Implementasi:**

Iterasi yang hanya menggunakan dictionary hasil adjustment tidak dapat menampilkan Product ID yang telah dihapus secara permanen dari dictionary tersebut.

Keterbatasan ini tidak memengaruhi hasil pada dataset praktik saat ini karena seluruh Product ID awal masih tersedia setelah proses adjustment.

#### 3. Conditional Expression

Conditional expression diperkenalkan sebagai pengetahuan tambahan untuk menentukan nilai variable berdasarkan kondisi Boolean dalam satu baris kode.

**Struktur dasar:**

`variable = value_if_true if condition else value_if_false`

**Implementasi pada praktik:**

`original_id = product_id if product_id in stock else "-"`

Expression tersebut memeriksa apakah Product ID tersedia sebagai key dalam dictionary awal.

Apabila kondisi bernilai `True`, variable `original_id` menerima nilai `product_id`.

Apabila kondisi bernilai `False`, variable `original_id` menerima string `"-"` sebagai placeholder.

Conditional expression memiliki fungsi yang setara dengan percabangan `if-else` sederhana, tetapi menggunakan penulisan yang lebih ringkas.

### Final Integrated Practice Evaluation

| Kriteria Evaluasi | Nilai |
|---|---:|
| Dictionary Creation and Initial Data | 100 |
| Addition and Update | 100 |
| Deletion and Reinsertion | 100 |
| Insertion Order | 100 |
| Sorting by Keys | 80 |
| Sorting by Values | 80 |
| Loop Variable Consistency | 100 |
| Accumulator and Stock Calculation | 100 |
| Dictionary Preservation | 100 |
| Runtime Validation | 100 |
| **Overall Score** | **96/100** |

**Status Evaluasi:** PASSED.

Pengurangan nilai pada Sorting by Keys dan Sorting by Values disebabkan oleh ketidaklengkapan laporan pasangan key-value, bukan kesalahan algoritma sorting.

Tidak dilakukan remedial tambahan. Kekurangan dan peluang peningkatan kode didokumentasikan tanpa menghambat progres pembelajaran.

### Rekapitulasi Hasil Evaluasi

| Learning Component | Nilai |
|---|---:|
| IO01 — Independent Exercise | 94.29/100 |
| IO02–IO03 — Runtime Evaluation | 100/100 |
| IO04.1 — Sorting by Keys | 100/100 |
| IO04.2 — Independent Warehouse Exercise | 100/100 |
| IO05 — Final Integrated Practice | 96/100 |
| **Rata-rata Evaluasi** | **98.06/100** |

Rata-rata dihitung menggunakan bobot yang sama untuk lima komponen evaluasi yang tercantum dalam tabel.

### Learning Outcomes

Setelah menyelesaikan materi Insertion Order, kompetensi yang berhasil dicapai meliputi:

- Memahami dan menerapkan konsep dictionary insertion order.
- Melakukan operasi addition, update, deletion, dan reinsertion.
- Membedakan insertion order dengan sorting order.
- Melakukan sorting berdasarkan key dan value.
- Mempertahankan integritas data inventory awal.
- Menghitung perubahan jumlah stok dan jumlah produk.
- Membandingkan kondisi inventory sebelum dan sesudah adjustment.
- Menyusun laporan dictionary secara berdampingan.
- Memahami penggunaan conditional expression sederhana.
- Mengidentifikasi peluang optimasi, efisiensi, dan peningkatan readability kode.

### Kesimpulan

Seluruh tujuan utama pembelajaran Dictionary Insertion Order telah berhasil dicapai melalui pembahasan teori, praktik mandiri, runtime validation, evaluasi, dan code review.

Hasil praktik menunjukkan kemampuan dalam mengintegrasikan berbagai konsep Python Dictionary untuk menyelesaikan permasalahan inventory analysis secara mandiri.

Peluang peningkatan kualitas kode yang telah diidentifikasi akan menjadi catatan untuk pengembangan kompetensi pada materi pembelajaran berikutnya.


## 7. Implementasi Praktis

Penerapan Python Dictionaries dalam pembelajaran ini
menggunakan studi kasus pengelolaan data persediaan
(Inventory Data Analysis).

Implementasi bertujuan untuk menghubungkan konsep dasar
Python Dictionaries dengan kebutuhan validasi, pengolahan,
dan analisis data.

### 7.1 — Dictionary Key Validity Analysis

#### A. Tujuan Analisis

- Mengidentifikasi objek hashable dan unhashable.
- Memvalidasi kandidat Dictionary Key.
- Menghitung jumlah kandidat valid dan invalid.
- Menghitung persentase validitas kandidat.
- Memvalidasi konsistensi hasil perhitungan.
- Menerapkan Exception Handling.

#### B. Dataset

| Candidate | Value | Data Type |
| --- | --- | --- |
| A | "P001" | String |
| B | 1001 | Integer |
| C | ("WH001", "P001") | Tuple |
| D | ["WH001", "P001"] | List |
| E | ("WH001", ["P001", "P002"]) | Tuple |
| F | ("WH001", ("P001", "P002")) | Tuple |
| G | {"warehouse": "WH001", "product": "P001"} | Dictionary |
| H | frozenset(["WH001", "P001"]) | Frozenset |

#### C. Implementasi Python

```python
candidate_keys = [
    "P001",
    1001,
    ("WH001", "P001"),
    ["WH001", "P001"],
    ("WH001", ["P001", "P002"]),
    ("WH001", ("P001", "P002")),
    {"warehouse": "WH001", "product": "P001"},
    frozenset(["WH001", "P001"])
]

valid_count = 0
invalid_count = 0

for key in candidate_keys:
    try:
        hash(key)
        valid_count += 1
        status = "Valid"
    except TypeError:
        invalid_count += 1
        status = "Invalid"

    print(f"{type(key).__name__:<12} | {status:<8} | {key}")

total_keys = len(candidate_keys)

valid_percentage = valid_count / total_keys * 100
invalid_percentage = invalid_count / total_keys * 100

count_validation = (
    valid_count + invalid_count == total_keys
)

print(f"Total Candidates   : {total_keys}")
print(f"Valid Keys         : {valid_count}")
print(f"Invalid Keys       : {invalid_count}")
print(f"Valid Percentage   : {valid_percentage:.2f}%")
print(f"Invalid Percentage : {invalid_percentage:.2f}%")
print(f"Count Validation   : {count_validation}")
```

#### D. Hasil Analisis

| Candidate | Hashability | Validation Status |
| --- | --- | --- |
| A | Hashable | Valid |
| B | Hashable | Valid |
| C | Hashable | Valid |
| D | Unhashable | Invalid |
| E | Unhashable | Invalid |
| F | Hashable | Valid |
| G | Unhashable | Invalid |
| H | Hashable | Valid |

#### E. Perhitungan Statistik

Jumlah kandidat:

N = 8

Jumlah kandidat valid:

V = 5

Jumlah kandidat invalid:

I = 3

Persentase validitas:

Valid Percentage = (V / N) × 100%

Valid Percentage = (5 / 8) × 100% = 62.50%

Persentase invaliditas:

Invalid Percentage = (I / N) × 100%

Invalid Percentage = (3 / 8) × 100% = 37.50%

Validasi jumlah kandidat:

V + I = N

5 + 3 = 8

#### F. Runtime Validation

```text
Total Candidates   : 8
Valid Keys         : 5
Invalid Keys       : 3
Valid Percentage   : 62.50%
Invalid Percentage : 37.50%
Count Validation   : True
```

#### G. Interpretasi Hasil

Sebanyak 62.50% kandidat memenuhi persyaratan teknis
Hashability, sedangkan 37.50% kandidat tidak memenuhi
persyaratan tersebut.

Hasil Count Validation menunjukkan bahwa seluruh kandidat
telah terklasifikasi sebagai valid atau invalid.

Validitas Hashability tidak secara otomatis menunjukkan
bahwa kandidat tersebut sesuai dengan kebutuhan bisnis.

Pemilihan Dictionary Key tetap harus mempertimbangkan
keunikan data, struktur dataset, dan unit of observation.

#### H. Batasan Implementasi

- Validasi hanya dilakukan berdasarkan Hashability.
- Validasi belum mencakup aturan bisnis.
- Perhitungan persentase mengasumsikan bahwa dataset
  memiliki minimal satu kandidat.

**Status: Completed**

---

### 7.2 — Single Key vs Composite Key Analysis

#### A. Latar Belakang

Dalam pengelolaan persediaan, satu produk dapat
tersimpan pada beberapa warehouse yang berbeda.

Penggunaan Product ID sebagai satu-satunya Dictionary Key
dapat menyebabkan value overwriting apabila Product ID
yang sama muncul pada warehouse berbeda.

Composite Key digunakan untuk membedakan persediaan
berdasarkan kombinasi Warehouse ID dan Product ID.

#### B. Unit of Observation

Unit of observation dalam studi kasus ini adalah
persediaan suatu produk pada satu warehouse.

Dengan demikian, setiap kombinasi Warehouse ID dan
Product ID merepresentasikan satu inventory record.

#### C. Dataset

| Warehouse ID | Product ID | Quantity |
| --- | --- | ---: |
| WH001 | P001 | 120 |
| WH001 | P002 | 85 |
| WH002 | P001 | 75 |
| WH002 | P002 | 40 |

#### D. Implementasi Python

```python
inventory_data = [
    ("WH001", "P001", 120),
    ("WH001", "P002", 85),
    ("WH002", "P001", 75),
    ("WH002", "P002", 40)
]

single_key_stock = {}
composite_key_stock = {}

for warehouse_id, product_id, quantity in inventory_data:
    single_key_stock[product_id] = quantity

    composite_key = (warehouse_id, product_id)
    composite_key_stock[composite_key] = quantity

print("Single Key Inventory")
print(single_key_stock)
print("Total Records:", len(single_key_stock))
print("Total Stock:", sum(single_key_stock.values()))

print("\nComposite Key Inventory")
print(composite_key_stock)
print("Total Records:", len(composite_key_stock))
print("Total Stock:", sum(composite_key_stock.values()))
```

#### E. Single Key Result

| Product ID | Quantity |
| --- | ---: |
| P001 | 75 |
| P002 | 40 |
| **Total Stock** | **115** |

Total Records: 2

#### F. Composite Key Result

| Warehouse ID | Product ID | Quantity |
| --- | --- | ---: |
| WH001 | P001 | 120 |
| WH001 | P002 | 85 |
| WH002 | P001 | 75 |
| WH002 | P002 | 40 |
| | **Total Stock** | **320** |

Total Records: 4

#### G. Perbandingan Hasil

| Metric | Single Key | Composite Key |
| --- | ---: | ---: |
| Input Records | 4 | 4 |
| Stored Records | 2 | 4 |
| Total Stock | 115 | 320 |
| Record Loss | 2 | 0 |
| Stock Understatement | 205 | 0 |

Persentase inventory record yang tidak terwakili:

Record Loss Percentage = (2 / 4) × 100% = 50%

Persentase understatement jumlah persediaan:

Stock Understatement Percentage
= (205 / 320) × 100%
= 64.06%

#### H. Interpretasi Hasil

Penggunaan Product ID sebagai Single Key menyebabkan
dua inventory record sebelumnya tertimpa oleh data
produk yang sama dari warehouse berbeda.

Akibatnya, hasil perhitungan total persediaan menjadi
lebih rendah daripada jumlah persediaan sebenarnya.

Penggunaan Composite Key mempertahankan seluruh
inventory record karena setiap kombinasi Warehouse ID
dan Product ID pada dataset tersebut bersifat unik.

#### I. Kesimpulan

Pemilihan Dictionary Key harus disesuaikan dengan
unit of observation dan kebutuhan analisis.

Product ID saja tidak cukup untuk merepresentasikan
persediaan produk pada beberapa warehouse.

Composite Key dapat membantu mempertahankan integritas
data selama kombinasi key sesuai dengan struktur dataset.

**Status: Completed**

---

### 7.3 — Exact Duplicate dan Conflicting Duplicate Detection

#### A. Tujuan Analisis

- Mengidentifikasi kemunculan Composite Key berulang.
- Membedakan Exact Duplicate dan Conflicting Duplicate.
- Mengidentifikasi perubahan Quantity.
- Memahami perilaku Dictionary Key Overwriting.
- Memvalidasi hasil penyimpanan inventory record.

#### B. Definisi Duplicate

Exact Duplicate merupakan kondisi ketika Composite Key
yang sama memiliki Quantity yang sama dengan record
yang sedang tersimpan.

Conflicting Duplicate merupakan kondisi ketika
Composite Key yang sama memiliki Quantity berbeda
dari record yang sedang tersimpan.

Definisi tersebut digunakan dalam konteks dataset
inventory snapshot dengan satu record yang diharapkan
untuk setiap kombinasi Warehouse ID dan Product ID.

#### C. Dataset A

| Record | Warehouse ID | Product ID | Quantity |
| --- | --- | --- | ---: |
| 1 | WH001 | P001 | 120 |
| 2 | WH001 | P002 | 82 |
| 3 | WH002 | P001 | 75 |
| 4 | WH002 | P002 | 40 |
| 5 | WH001 | P002 | 82 |
| 6 | WH002 | P002 | 40 |
| 7 | WH001 | P002 | 41 |

#### D. Implementasi Python

```python
inventory_data = [
    ("WH001", "P001", 120),
    ("WH001", "P002", 82),
    ("WH002", "P001", 75),
    ("WH002", "P002", 40),
    ("WH001", "P002", 82),
    ("WH002", "P002", 40),
    ("WH001", "P002", 41)
]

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

print("\nSingle Key Report")
print("=" * 50)

for key, value in single_key_stock.items():
    print(f"{key} : {value}")

print(f"{'Total Records':<15}: {len(single_key_stock)}")
print(f"{'Total Stock':<15}: {sum(single_key_stock.values())}")

print("\nComposite Key Inventory")
print("=" * 50)

for key, value in composite_key_stock.items():
    print(f"{key} : {value}")

print(f"{'Total Records':<15}: {len(composite_key_stock)}")
print(f"{'Total Stock':<15}: {sum(composite_key_stock.values())}")
```

#### E. Runtime Validation — Dataset A

```text
Exact Duplicate: ('WH001', 'P002')
Exact Duplicate: ('WH002', 'P002')
Conflict Duplicate: ('WH001', 'P002')
Old Quantity: 82
New Quantity: 41

Single Key Report
==================================================
P001 : 75
P002 : 41
Total Records  : 2
Total Stock    : 116

Composite Key Inventory
==================================================
('WH001', 'P001') : 120
('WH001', 'P002') : 41
('WH002', 'P001') : 75
('WH002', 'P002') : 40
Total Records  : 4
Total Stock    : 276
```

#### F. Duplicate Analysis — Dataset A

| Metric | Result |
| --- | ---: |
| Total Input Records | 7 |
| Unique Composite Keys | 4 |
| Exact Duplicates | 2 |
| Conflicting Duplicates | 1 |
| Total Repeated Records | 3 |

Repeated Record Percentage:

(3 / 7) × 100% = 42.86%

Exact Duplicate Percentage:

(2 / 7) × 100% = 28.57%

Conflicting Duplicate Percentage:

(1 / 7) × 100% = 14.29%

Validasi jumlah record:

Unique Records + Repeated Records = Input Records

4 + 3 = 7

#### G. Independent Experiment — Dataset B

Eksperimen mandiri dilakukan dengan mengubah jumlah
record dan Quantity pada dataset sebelumnya.

```python
inventory_data = [
    ("WH001", "P001", 120),
    ("WH001", "P002", 82),
    ("WH002", "P001", 75),
    ("WH002", "P002", 40),
    ("WH001", "P002", 82),
    ("WH001", "P002", 90)
]
```

Hasil analisis:

| Metric | Result |
| --- | ---: |
| Total Input Records | 6 |
| Unique Composite Keys | 4 |
| Exact Duplicates | 1 |
| Conflicting Duplicates | 1 |
| Total Repeated Records | 2 |
| Single Key Records | 2 |
| Single Key Total Stock | 165 |
| Composite Key Records | 4 |
| Composite Key Total Stock | 325 |

#### H. Perbandingan Eksperimen

| Metric | Dataset A | Dataset B |
| --- | ---: | ---: |
| Input Records | 7 | 6 |
| Unique Composite Keys | 4 | 4 |
| Exact Duplicates | 2 | 1 |
| Conflicting Duplicates | 1 | 1 |
| Repeated Records | 3 | 2 |
| Repeated Record Percentage | 42.86% | 33.33% |
| Single Key Total Stock | 116 | 165 |
| Composite Key Total Stock | 276 | 325 |

#### I. Interpretasi Hasil

Penambahan record dengan Composite Key yang sama
tidak meningkatkan jumlah key unik dalam Dictionary.

Apabila Quantity sama dengan value yang sedang tersimpan,
record diklasifikasikan sebagai Exact Duplicate.

Apabila Quantity berbeda, record diklasifikasikan
sebagai Conflicting Duplicate.

Dalam implementasi ini, Dictionary menggunakan pendekatan
last-value overwriting, yaitu value terakhir menggantikan
value sebelumnya.

#### J. Batasan Implementasi

- Program membandingkan Quantity baru dengan Quantity
  yang sedang tersimpan, bukan seluruh riwayat record.
- Conflicting Duplicate belum diselesaikan menggunakan
  aturan bisnis tertentu.
- Program belum mempertimbangkan timestamp transaksi.
- Value terakhir belum tentu merupakan value yang benar.
- Hasil total persediaan bergantung pada urutan input
  apabila terdapat Conflicting Duplicate.
- Duplicate Detection masih terbatas pada Warehouse ID,
  Product ID, dan Quantity.

Dalam dataset transaksi, perubahan Quantity tidak selalu
menunjukkan kesalahan data. Perubahan tersebut dapat
merepresentasikan aktivitas operasional yang valid.

Oleh karena itu, aturan Duplicate Detection harus
disesuaikan dengan karakteristik dataset.

**Status: Completed**

---

### 7.4 — Kompetensi Praktis yang Diperoleh

| Competency | Status |
| --- | --- |
| Dictionary Key Validation | Completed |
| Exception Handling | Completed |
| Tuple Unpacking | Completed |
| Dictionary Assignment | Completed |
| Dictionary Membership Testing | Completed |
| Single Key Implementation | Completed |
| Composite Key Implementation | Completed |
| Dictionary Iteration | Completed |
| Dictionary Key Overwriting | Completed |
| Exact Duplicate Detection | Completed |
| Conflicting Duplicate Detection | Completed |
| Statistical Percentage Calculation | Completed |
| Count Validation | Completed |
| Independent Experimentation | Completed |
| Runtime Validation | Completed |

Status Completed pada tabel tersebut menunjukkan bahwa
kompetensi telah diterapkan dalam studi kasus ini,
bukan berarti seluruh lesson terkait dalam Master Roadmap
telah diselesaikan.

### 7.5 — Kesimpulan Implementasi Praktis

Python Dictionaries dapat digunakan untuk mendukung
proses validasi, pemetaan, penyimpanan, dan analisis data.

Pemilihan Dictionary Key yang tepat memiliki pengaruh
langsung terhadap integritas data dan ketepatan hasil
perhitungan.

Hashability merupakan persyaratan teknis, sedangkan
keunikan key berdasarkan unit of observation merupakan
bagian dari kebutuhan analisis dan aturan bisnis.

Eksperimen yang dilakukan menunjukkan bahwa penggunaan
Single Key yang tidak sesuai dapat menyebabkan
kehilangan representasi inventory record.

Penggunaan Composite Key dan Duplicate Detection dapat
membantu mengidentifikasi permasalahan tersebut.

Namun, penanganan Conflicting Duplicate tetap membutuhkan
aturan bisnis untuk menentukan record yang benar.

Seluruh kode praktik dan eksperimen pembelajaran
tersedia dalam:

[`practice/04_python_dictionaries.py`](../practice/04_python_dictionaries.py)

**Final Integrated Practice: Completed**

**Runtime Validation: Passed**


## 8. Evaluasi Pembelajaran

### 8.1 — Tujuan Evaluasi

Evaluasi pembelajaran bertujuan untuk mengukur perkembangan
pemahaman konsep, kemampuan implementasi Python, kemampuan
berpikir analitis, dan ketepatan hasil pengolahan data.

Aspek evaluasi meliputi:

- Conceptual Understanding.
- Logical Reasoning.
- Mathematical Calculation.
- Python Implementation.
- Independent Experimentation.
- Code Review.
- Runtime Validation.
- Practical Application.

### 8.2 — Hashable Keys Evaluation

#### A. Nested Tuple Hashability

| Evaluation | Score | Status |
| --- | ---: | --- |
| Initial Evaluation (D01.2.3-E3) | 60/100 | Reviewed |
| Remedial 01 | 100/100 | Passed |
| Conceptual Evaluation | 100/100 | Passed |
| Runtime Validation | 100/100 | Passed |

Kesalahan pada evaluasi awal berkaitan dengan pemahaman
hubungan antara Immutability dan Hashability.

Setelah dilakukan pembahasan dan eksperimen, pemahaman
mengenai Nested Tuple Hashability berhasil ditingkatkan.

Kompetensi yang diperoleh:

- Memahami karakteristik Tuple.
- Mengidentifikasi objek mutable di dalam Tuple.
- Memahami persyaratan Hashability pada Nested Tuple.
- Mengidentifikasi penyebab TypeError.
- Memahami perbedaan Immutability dan Hashability.

#### B. Hash Consistency

| Evaluation | Score | Status |
| --- | ---: | --- |
| HC01 — Conceptual Evaluation | 95/100 | Passed |
| HC01 — Runtime Validation | 100/100 | Passed |

Kompetensi yang diperoleh:

- Memahami konsistensi nilai hash.
- Memahami penggunaan fungsi hash().
- Memahami hubungan Hashability dan Hash Stability.
- Memvalidasi konsistensi hash dalam satu proses Python.

#### C. Equality and Hash Relationship

| Evaluation | Score | Status |
| --- | ---: | --- |
| HC02 — Conceptual Evaluation | 90/100 | Passed |
| HC02 — Runtime Validation | 100/100 | Passed |

Kompetensi yang diperoleh:

- Memahami perbedaan Equality dan Identity.
- Memahami hubungan Equality dan Hash.
- Memahami bahwa objek setara harus memiliki hash sama
  apabila keduanya hashable.
- Memahami bahwa hash sama tidak menjamin Equality.

#### D. Hash Collision

**Status: Passed**

Kompetensi yang diperoleh:

- Memahami konsep Hash Collision.
- Mengidentifikasi kondisi terjadinya Hash Collision.
- Memahami Pigeonhole Principle.
- Memahami bahwa Hash Collision tidak selalu menyebabkan
  Dictionary Key Overwriting.
- Memahami keterbatasan hash sebagai pengenal unik.

#### E. Hash Randomization dan PYTHONHASHSEED

| Evaluation | Score | Status |
| --- | ---: | --- |
| Conceptual Evaluation | 100/100 | Passed |
| Combined Runtime Validation | 100/100 | Passed |
| Advanced Conceptual Evaluation | 98/100 | Passed |
| PYTHONHASHSEED Runtime Validation | 100/100 | Passed |
| Final Evaluation — Initial Attempt | 60/100 | Reviewed |
| Final Evaluation — Remedial 01 | 100/100 | Passed |

Rata-rata evaluasi berdasarkan percobaan awal:

(100 + 100 + 98 + 100 + 60) / 5 = 91.60

Rata-rata evaluasi setelah perbaikan:

(100 + 100 + 98 + 100 + 100) / 5 = 99.60

Nilai awal tetap dipertahankan sebagai bagian dari
riwayat perkembangan pembelajaran.

Kompetensi yang diperoleh:

- Memahami Hash Randomization.
- Memahami perbedaan hash dalam satu proses dan
  antarproses Python.
- Memahami penggunaan PYTHONHASHSEED.
- Memahami pengaruh hash seed terhadap nilai hash String.
- Memahami bahwa perubahan hash seed tidak mengubah
  nilai asli objek maupun hasil Equality.
- Memahami keterbatasan fungsi hash() sebagai
  persistent identifier.

### 8.3 — Final Integrated Evaluation

#### A. Dictionary Key Validity Analysis

| Evaluation | Score | Status |
| --- | ---: | --- |
| FE01-Q1 — Conceptual Evaluation | 76/100 | Reviewed |
| FE01 — Runtime Validation | 100/100 | Passed |

Rincian penilaian konseptual:

| Assessment Component | Score | Maximum Score |
| --- | ---: | ---: |
| Data Type Identification | 15 | 15 |
| Key Validity Classification | 21 | 25 |
| Conceptual Reasoning | 14 | 20 |
| Mathematical Calculation | 12 | 15 |
| Business Application | 14 | 25 |
| **Total Score** | **76** | **100** |

Catatan evaluasi:

- Integer merupakan objek hashable meskipun bukan
  objek iterable.
- Hashability tidak ditentukan oleh kemampuan
  suatu objek untuk diiterasi.
- Hasil perhitungan harus konsisten dengan hasil
  klasifikasi kandidat.
- List tidak dapat digunakan sebagai Composite Key
  pada Python Dictionary.
- Validitas teknis Dictionary Key harus dibedakan
  dari kesesuaian key berdasarkan kebutuhan bisnis.

Setelah pembahasan hasil evaluasi, pembelajaran
dilanjutkan melalui implementasi praktis tanpa
melakukan remedial tambahan.

#### B. Final Integrated Practice

Implementasi praktis mencakup:

- Dictionary Key Validity Analysis.
- Single Key vs Composite Key Analysis.
- Dictionary Key Overwriting.
- Exact Duplicate Detection.
- Conflicting Duplicate Detection.
- Independent Dataset Experimentation.
- Runtime Validation.

Hasil evaluasi:

| Assessment Component | Score | Maximum Score |
| --- | ---: | ---: |
| Implementation Logic | 25 | 25 |
| Duplicate Detection | 25 | 25 |
| Runtime Validation | 25 | 25 |
| Independent Experimentation | 15 | 15 |
| Report Formatting | 10 | 10 |
| **Total Score** | **100** | **100** |

**Final Integrated Practice: Passed**

**Final Runtime Validation: Passed**

Penilaian tersebut didasarkan pada kode dan hasil
runtime yang diperoleh selama pembelajaran.

Penilaian tidak merepresentasikan pengujian menyeluruh
terhadap seluruh kemungkinan dataset dan kondisi program.

### 8.4 — Ringkasan Kompetensi

| Competency | Status |
| --- | --- |
| Dictionary Fundamentals | Completed |
| Dictionary Mutability | Completed |
| Unique Keys | Completed |
| Hashable Keys | Completed |
| Nested Tuple Hashability | Completed |
| Hash Consistency | Completed |
| Equality and Hash Relationship | Completed |
| Hash Collision | Completed |
| Hash Randomization | Completed |
| PYTHONHASHSEED | Completed |
| Exception Handling | Practiced |
| Dictionary Key Validation | Practiced |
| Single Key and Composite Key | Practiced |
| Duplicate Detection | Practiced |
| Statistical Calculation | Practiced |
| Independent Experimentation | Practiced |

Keterangan:

- Completed menunjukkan bahwa pembelajaran konsep
  terkait telah diselesaikan.
- Practiced menunjukkan bahwa kompetensi telah
  diterapkan dalam studi kasus pembelajaran, tetapi
  belum tentu seluruh lesson terkait telah diselesaikan.

### 8.5 — Learning Reflection

Pembelajaran Python Dictionaries memberikan pemahaman
bahwa pemilihan struktur data dan Dictionary Key memiliki
pengaruh terhadap integritas data serta ketepatan hasil
analisis.

Eksperimen menunjukkan bahwa kesalahan dalam menentukan
key dapat menyebabkan value overwriting dan kehilangan
representasi data.

Pemahaman Hashability perlu disertai pemahaman mengenai
unit of observation, keunikan data, dan aturan bisnis.

Pendekatan pembelajaran berbasis praktik membantu
menghubungkan konsep Python dengan kebutuhan analisis
data secara lebih konkret.

Kesalahan selama pembelajaran digunakan sebagai bahan
evaluasi untuk meningkatkan pemahaman, bukan sebagai
hambatan untuk melanjutkan materi berikutnya.

---

## 9. Riwayat Perkembangan Pembelajaran

### 9.1 — Learning Timeline

| Date | Learning Activity | Status |
| --- | --- | --- |
| 22 November 2026 | Memulai pembelajaran Python Dictionaries | Completed |
| 22–30 November 2026 | Dictionary Fundamentals dan Dictionary Characteristics | In Progress |
| 30 November 2026 | Nested Tuple Hashability | Completed |
| 30 November 2026 | Hash Consistency | Completed |
| 30 November 2026 | Equality and Hash Relationship | Completed |
| 30 November 2026 | Hash Collision | Completed |
| 30 November–1 Desember 2026 | Hash Randomization dan PYTHONHASHSEED | Completed |
| 1 Desember 2026 | Final Integrated Conceptual Evaluation | Reviewed |
| 2 Desember 2026 | Dictionary Key Validity Analysis | Completed |
| 2 Desember 2026 | Single Key vs Composite Key Analysis | Completed |
| 2 Desember 2026 | Duplicate Detection | Completed |
| 2 Desember 2026 | Independent Experimentation | Completed |
| 2 Desember 2026 | Final Integrated Practice | Completed |
| 2 Desember 2026 | Learning Methodology Adjustment | Completed |
| 2 Desember 2026 | GitHub Learning Documentation | In Progress |

### 9.2 — Learning Methodology Evolution

#### A. Structured Learning

Pada tahap awal, pembelajaran menggunakan pendekatan
terstruktur yang mencakup:

- Theory.
- Practice.
- Exercise.
- Evaluation.
- Documentation.

Pendekatan tersebut digunakan untuk membangun
pemahaman fundamental Python secara sistematis.

#### B. Mastery-Based Learning and Adaptive Evaluation

Pembelajaran kemudian dikembangkan menggunakan
pendekatan Mastery-Based Learning dan Adaptive Evaluation.

Pendekatan tersebut memberikan perhatian terhadap
pemahaman konsep, prediksi matematis, implementasi
mandiri, dan validasi hasil runtime.

Selama penerapannya, ditemukan bahwa evaluasi yang
terlalu terfragmentasi dan pembahasan konsep secara
berulang dapat memperlambat progres pembelajaran.

#### C. Practice-First Learning

**Effective Date: 2 Desember 2026**

Metode pembelajaran disesuaikan menjadi Practice-First
Learning dengan pendekatan Practical-Oriented Learning
dan Adaptive Evaluation v2.0.

Prinsip pembelajaran:

- Mengutamakan praktik coding secara langsung.
- Memberikan penjelasan teori secara ringkas.
- Menggunakan contoh kode sebelum praktik mandiri.
- Mendorong eksperimen dan eksplorasi mandiri.
- Membahas konsep berdasarkan kebutuhan praktik.
- Menghindari evaluasi konseptual yang berulang.
- Tidak menggunakan remedial sebagai tahapan wajib.
- Mencatat kelemahan konsep tanpa menghambat progres.
- Mempertahankan dokumentasi GitHub.
- Mempertahankan Mini Project sebagai penerapan
  kompetensi pembelajaran.

Perubahan metode tersebut bertujuan untuk meningkatkan
efisiensi pembelajaran tanpa mengabaikan pemahaman
konsep dan ketepatan implementasi.

### 9.3 — Learning Scope Adjustment

**Effective Date: 2 Desember 2026**

| Learning Level | Status | Priority |
| --- | --- | --- |
| Level 1 — Fundamental | In Progress | Current Priority |
| Level 2 — Intermediate | Deferred | Future Learning |
| Level 3 — Advanced & Data Analysis | Deferred | Future Learning |

Prioritas pembelajaran saat ini adalah menyelesaikan
Level 1 — Fundamental sebelum melanjutkan ke materi
fundamental Python lainnya.

Level 2 dan Level 3 tetap dipertahankan dalam roadmap
jangka panjang dan tidak dihapus dari rencana pembelajaran.

### 9.4 — Current Learning Checkpoint

| Information | Detail |
| --- | --- |
| Checkpoint Date | 2 Desember 2026 |
| Repository | python-data-analysis-learning |
| Branch | main |
| Current Level | Level 1 — Fundamental |
| Current Lesson | Lesson 01 — Introduction to Dictionaries |
| Current Material | 01.2.3 — Hashable Keys |
| Learning Progress | 95% |
| Conceptual Learning | Completed |
| Practical Implementation | Completed |
| Final Integrated Practice | Passed — 100/100 |
| Runtime Validation | Passed |
| GitHub Documentation | In Progress |
| Git Commit & Push | Pending |
| Next Material | 01.2.4 — Insertion Order |

Practice File:

[`practice/04_python_dictionaries.py`](../practice/04_python_dictionaries.py)

Documentation File:

`docs/python_dictionaries.md`

### 9.5 — Remaining Activities

- [x] Conceptual Learning
- [x] Practical Implementation
- [x] Final Integrated Practice
- [x] Runtime Validation
- [x] Repository Status Checking
- [x] Practice File Inspection
- [x] Practice File Completeness — User Confirmed
- [x] Learning Roadmap Documentation
- [x] Conceptual Learning Documentation
- [x] Practical Implementation Documentation
- [x] Learning Evaluation Documentation
- [x] Learning History Documentation
- [ ] Git Diff and Final Review
- [ ] Git Commit
- [ ] Git Push
- [ ] Lesson Completion
- [ ] Master Checkpoint Integration

### 9.6 — Next Learning Plan

Setelah dokumentasi dan publikasi GitHub selesai,
pembelajaran akan dilanjutkan ke:

**Lesson 01.2.4 — Insertion Order**

Pembelajaran berikutnya menggunakan pendekatan
Practice-First Learning dengan mengutamakan praktik,
eksperimen mandiri, dan pemahaman konsep melalui
implementasi Python.

Progres Master Roadmap Python for Data Analysis
tidak mengalami perubahan persentase akibat
penyesuaian ruang lingkup pembelajaran Dictionaries.

## 10. Referensi

Referensi utama yang digunakan dalam pembelajaran:

- [Python Official Documentation](https://docs.python.org/3/)
- [Python Tutorial — Data Structures](https://docs.python.org/3/tutorial/datastructures.html)
- [Python Standard Types — Mapping Types](https://docs.python.org/3/library/stdtypes.html#mapping-types-dict)
- [Python Built-in Functions](https://docs.python.org/3/library/functions.html)
- [Python for Data Analysis Roadmap](https://roadmap.sh/python-data-analysis)