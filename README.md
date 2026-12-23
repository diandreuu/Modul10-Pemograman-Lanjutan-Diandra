# Modul 10: Magic Methods Python

Project ini berisi contoh dan latihan **magic methods** di Python. Materinya menunjukkan bagaimana objek buatan kita dapat digunakan dengan cara yang terasa alami, seperti ditampilkan dengan `print()`, dibandingkan dengan `==`, dijumlahkan dengan `+`, atau dihitung dengan `len()`.

README ini ditujukan untuk pemula. Tidak perlu menghafal semua metodenya sekaligus; pahami dulu bahwa Python akan memanggil metode tertentu saat kita menggunakan operasi tertentu.

## Apa itu magic methods?

Magic methods adalah metode khusus yang namanya diawali dan diakhiri dua garis bawah, contohnya `__init__` dan `__add__`. Nama ini juga kadang disebut **dunder methods**, dari kata *double underscore*.

Contoh pemetaan operasi:

| Operasi yang kita tulis | Magic method yang dipanggil |
| --- | --- |
| Membuat objek, misalnya `Person("Ani", 20)` | `__init__` |
| `print(objek)` | `__str__` |
| `repr(objek)` | `__repr__` |
| `objek1 == objek2` | `__eq__` |
| `objek1 + objek2` | `__add__` |
| `len(objek)` | `__len__` |

`self` adalah objek yang sedang menjalankan metode. Pada metode seperti `__add__`, parameter `other` biasanya adalah objek di sebelah kanan operator.

## Isi project

| File | Yang dipelajari |
| --- | --- |
| `MagicMethod_init.py` | Mengisi atribut objek saat objek dibuat dengan `__init__`. |
| `MagicMethod_str.py` | Membuat tampilan objek yang mudah dibaca dengan `__str__`. |
| `MagicMethod_repr.py` | Membuat representasi objek yang lebih informatif dengan `__repr__`. |
| `MagicMethod_eq.py` | Menentukan kapan dua objek dianggap sama dengan `__eq__`. |
| `MagicMethod_add.py` | Menentukan cara menjumlahkan objek dengan `__add__`. |
| `MagicMethod_len.py` | Menentukan hasil `len(objek)` dengan `__len__`. |
| `Latihan_MagicMethod.py` | Menggabungkan beberapa magic methods dalam kelas `Rectangle`. |
| `Implementasi_MagicMethods.py` | Contoh kelas `Vector` dengan penjumlahan, perkalian, representasi, dan panjang vektor. |
| `StudiKasus_ImplementasiMagicMethods.py` | Studi kasus lain tentang kelas `Vector`. |
| `Tugas_MagicMethod.py` | Studi kasus kelas `Time`, termasuk menampilkan, membandingkan, dan menjumlahkan waktu. |

## Urutan belajar yang disarankan

1. Mulai dari `MagicMethod_init.py` untuk memahami bagaimana objek menerima data awal.
2. Buka `MagicMethod_str.py` dan `MagicMethod_repr.py` untuk membandingkan dua cara menampilkan objek.
3. Pelajari `MagicMethod_eq.py` untuk melihat bagaimana `==` membandingkan isi objek.
4. Lanjutkan ke `MagicMethod_add.py` untuk memahami bagaimana `+` dapat bekerja pada objek.
5. Buka `MagicMethod_len.py` untuk melihat hubungan `__len__` dengan fungsi `len()`.
6. Setelah memahami contoh satu per satu, pelajari `Latihan_MagicMethod.py`, lalu contoh `Vector` dan `Time`.

## Cara menjalankan contoh

Pastikan Python sudah terpasang. Buka terminal di folder project, lalu jalankan salah satu file. Contohnya:

```bash
python MagicMethod_add.py
```

Di beberapa komputer Windows, perintahnya mungkin menggunakan `py`:

```bash
py MagicMethod_add.py
```

Ganti nama file pada perintah tersebut untuk mencoba contoh yang lain, misalnya `python Tugas_MagicMethod.py`. Setiap file dapat dijalankan secara terpisah.

## Memahami contoh `Vector`

Pada file implementasi `Vector`, objek menyimpan dua nilai, `x` dan `y`. Misalnya:

```python
v1 = Vector(3, 4)
v2 = Vector(1, 2)
v3 = v1 + v2
```

Python memanggil `v1.__add__(v2)` ketika menemukan `v1 + v2`. Metode tersebut menjumlahkan masing-masing koordinat, sehingga hasilnya adalah `Vector(4, 6)`.

Kelas itu juga mendefinisikan `__mul__`, sehingga `v1 * 3` menghasilkan `Vector(9, 12)`. Sementara itu, `len(v1)` menjalankan `__len__`. Contoh menghitung panjang vektor menggunakan rumus Pythagoras: akar dari `x² + y²`. Untuk `(3, 4)`, hasilnya `5`.

## Catatan penting

- Magic method menentukan perilaku yang kita inginkan untuk kelas sendiri; operator `+` tidak otomatis tahu cara menjumlahkan semua jenis objek.
- `__str__` biasanya ditujukan agar tampilan objek mudah dibaca. `__repr__` biasanya menampilkan informasi yang lebih jelas untuk membantu saat memeriksa objek.
- Pada contoh `Rectangle`, penjumlahan dilakukan dengan menjumlahkan panjang dan lebar masing-masing. Itu adalah aturan yang dipilih untuk contoh tersebut.
- Contoh-contoh ini dibuat untuk latihan konsep. Validasi nilai, misalnya memastikan waktu tidak memiliki menit di luar rentang 0–59, belum menjadi fokus utama.
