# Tubes_AKA_Kelompok_Padmagriya15

Aplikasi perbandingan efisiensi algoritma **Iteratif** dan **Rekursif** dalam memvalidasi **Palindrome Komplemen DNA** (`A <-> T` dan `G <-> C`) lengkap dengan visualisasi interaktif berbasis Streamlit.

---

## Struktur File

| File | Penjelasan |
| --- | --- |
| `streamlit_palindrome_app.py` | Aplikasi web utama berbasis Streamlit. Berisi implementasi algoritma pengecekan palindrome DNA (`PalindromeChecker`), generator DNA, visualisasi langkah demi langkah (auto-play & step inspector), pengukuran performa, serta grafik perbandingan Altair. |
| `palindrome_comparison.py` | Skrip Python/CLI (`DNAAnalyzer`) untuk eksperimen perbandingan runtime dan pembuatan grafik `runtime_palindrome_random.png`. |
| `runtime_palindrome_random.png` | Gambar hasil grafik perbandingan runtime dari skrip eksperimen. |
| `logo.png` | Aset logo proyek. |
| `README.md` | Dokumentasi proyek, cara menjalankan, dan penjelasan lokasi algoritma serta pengukuran performa. |

---

## Cara Menjalankan

### 1. Prasyarat
Pastikan Python sudah terpasang, lalu install library yang dibutuhkan:

```bash
pip install streamlit altair
```

### 2. Menjalankan Aplikasi Web (Streamlit)
Jalankan perintah berikut di direktori proyek:

```bash
streamlit run streamlit_palindrome_app.py
```

Setelah berjalan, buka URL lokal yang tampil di terminal (umumnya `http://localhost:8501`).

### 3. Menjalankan Skrip Perbandingan CLI (Opsional)
```bash
python palindrome_comparison.py
```

---

## Penjelasan Lokasi Algoritma (`streamlit_palindrome_app.py`)

Kedua algoritma berada di dalam class `PalindromeChecker` (`L326–L405`).

### 1. Algoritma Iteratif
- **Lokasi:** `streamlit_palindrome_app.py` baris **339–360** (`PalindromeChecker.check_iterative`)
- **Cara Kerja:**
  - Menggunakan teknik *two-pointer*: `left = 0` (awal string) dan `right = len(text) - 1` (akhir string) (`L343–L344`).
  - Melakukan perulangan `while left < right:` (`L346`):
    - Mencatat langkah `(left, right)` dan menambah penghitung `self.iterative_comparisons += 1` (`L347–L348`).
    - Mengecek apakah `text[left]` cocok dengan komplemen `text[right]` (`self.complement.get(text[right])`) (`L353`). Jika tidak cocok, langsung mengembalikan `False, steps` (*early exit*).
    - Menggeser pointer ke dalam: `left += 1` dan `right -= 1` (`L357–L358`).
  - Jika loop selesai tanpa ketidakcocokan, mengembalikan `True, steps` (`L360`).
- **Kompleksitas:** Waktu $O(n)$, Ruang $O(1)$ (tidak menggunakan *call stack* tambahan).
- **Pseudocode:**
```text
FUNCTION CheckIterative(text)
    left  <- 0
    right <- LENGTH(text) - 1
    comparisons <- 0

    WHILE left < right DO
        comparisons <- comparisons + 1
        IF text[left] != Complement(text[right]) THEN
            RETURN FALSE
        ENDIF
        left  <- left + 1
        right <- right - 1
    ENDWHILE

    RETURN TRUE
ENDFUNCTION
```

### 2. Algoritma Rekursif
- **Lokasi:** `streamlit_palindrome_app.py` baris **362–391** (`PalindromeChecker.check_recursive`)
- **Cara Kerja:**
  - Menginisialisasi `steps`, `recursive_comparisons`, `recursive_depth`, dan `max_recursive_depth` pada pemanggilan pertama (`L365–L372`).
  - **Base case** (`L374–L375`): jika `right - left + 1 <= 1` (panjang tersisa 0 atau 1 karakter), kembalikan `True, steps`.
  - Menaikkan kedalaman rekursi `self.recursive_depth += 1` dan memperbarui `self.max_recursive_depth` (`L377–L378`).
  - Mencatat langkah dan menambah `self.recursive_comparisons += 1` (`L380–L381`).
  - Mengecek kecocokan komplemen `text[left] != self.complement.get(text[right])` (`L385–L387`); jika tidak cocok, kurangi `recursive_depth` lalu kembalikan `False, steps`.
  - **Recursive case** (`L389–L391`): memanggil `self.check_recursive(text, left + 1, right - 1, ...)` untuk sub-masalah di bagian dalam, lalu menurunkan `self.recursive_depth -= 1` saat *stack* kembali (*unwind*).
- **Kompleksitas:** Waktu $O(n)$, Ruang $O(n)$ karena *call stack* rekursi sedalam $n/2$.
- **Pseudocode:**
```text
FUNCTION CheckRecursive(text, left, right)
    IF right - left + 1 <= 1 THEN
        RETURN TRUE                         // Base case: panjang <= 1
    ENDIF

    depth <- depth + 1
    max_depth <- MAX(max_depth, depth)
    comparisons <- comparisons + 1

    IF text[left] != Complement(text[right]) THEN
        depth <- depth - 1
        RETURN FALSE                        // Mismatch
    ENDIF

    result <- CheckRecursive(text, left + 1, right - 1)
    depth <- depth - 1
    RETURN result
ENDFUNCTION
```

---

## Algoritma Pengukuran Kecepatan & Metrik Performa

Pengukuran performa dilakukan secara **terpisah dari proses animasi/visualisasi** agar waktu jeda (`time.sleep`) tidak mengotori hasil benchmark:

1. **Pengukuran Waktu Eksekusi Murni (`run_and_store_simulation`, `L553–L585`):**
   - Menggunakan `time.perf_counter()` (timer beresolusi tinggi) sebelum dan sesudah pemanggilan algoritma tanpa callback visualisasi:
     - **Iteratif (`L558–L560`):** `start_iter = perf_counter()` $\rightarrow$ `check_iterative(test_data)` $\rightarrow$ `time_iter = perf_counter() - start_iter`.
     - **Rekursif (`L564–L566`):** `start_rec = perf_counter()` $\rightarrow$ `check_recursive(test_data)` $\rightarrow$ `time_rec = perf_counter() - start_rec`.

2. **Jumlah Perbandingan & Kedalaman Rekursi:**
   - `iterative_comparisons` (`L348`, disimpan di `L561`) menghitung berapa kali pasangan karakter dibandingkan pada algoritma iteratif.
   - `recursive_comparisons` (`L381`, disimpan di `L567`) menghitung jumlah perbandingan pada algoritma rekursif.
   - `max_recursive_depth` (`L378`, disimpan di `L568`) mencatat kedalaman maksimum *call stack* yang tercapai selama rekursi.

3. **Perbandingan Selisih & Estimasi Memori (`render_simulation`, `L721–L730`):**
   - **Algoritma lebih cepat (`L726`):** membandingkan `time_iter < time_rec`.
   - **Selisih waktu absolut (`L727`):** `diff_sec = abs(time_iter - time_rec)`.
   - **Selisih persentase (`L729`):** `diff_pct = (diff_sec / max_time) * 100` (dengan guard `max_time > 0`).
   - **Estimasi memori rekursif (`L730`):** `memory_est = max_rec_depth * 8` (estimasi 8 byte per frame *call stack*).

4. **Visualisasi Grafik Interaktif (`L761–L812`):**
   - Menggunakan **Altair** pada tab **Grafik Perbandingan** untuk menampilkan bar chart waktu eksekusi (dalam ms) serta perbandingan jumlah langkah dan kedalaman rekursi.

### Pseudocode Pengukuran Benchmark
```text
PROCEDURE BenchmarkAlgorithms(text)
    // 1. Ukur Iteratif (tanpa jeda visualisasi)
    start_iter <- PerfCounter()
    is_valid_iter, steps_iter <- CheckIterative(text)
    time_iter <- PerfCounter() - start_iter

    // 2. Ukur Rekursif (tanpa jeda visualisasi)
    start_rec <- PerfCounter()
    is_valid_rec, steps_rec <- CheckRecursive(text, 0, LENGTH(text) - 1)
    time_rec <- PerfCounter() - start_rec

    // 3. Hitung Selisih & Estimasi Memori
    diff_sec   <- ABS(time_iter - time_rec)
    diff_pct   <- (diff_sec / MAX(time_iter, time_rec)) * 100
    memory_est <- max_depth * 8
ENDPROCEDURE
```
