# RSP-Tubes-IF2224
> Compiler untuk bahasa PASCAL-S dengan menggunakan Bahasa Python

<br>

<!-- CONTRIBUTOR -->
 <div align="center" id="contributor">
   <strong>
     <h3> RSP - RudalSekeloaPlus </h3>
     <table align="center">
       <tr align="center">
         <td>NIM</td>
         <td>Name</td>
         <td>GitHub</td>
       </tr>
       <tr align="center">
         <td>13523004</td>
         <td>Razi Rachman Widyadhana</td>
         <td align="center" >
           <div style="margin-right: 20px;">
           <a href="https://github.com/zirachw" ><img src="https://avatars.githubusercontent.com/u/148220821?v=4" width="48px;" alt=""/>
             <br/> <sub><b> @zirachw </b></sub></a><br/>
           </div>
         </td>
       </tr>
       <tr align="center">
         <td>13523090</td>
         <td>Nayaka Ghana Subrata</td>
         <td align="center" >
           <div style="margin-right: 20px;">
           <a href="https://github.com/Nayekah" ><img src="https://avatars.githubusercontent.com/u/138268904?v=4" width="48px;" alt=""/>
             <br/> <sub><b> @Nayekah </b></sub></a><br/>
           </div>
         </td>
       </tr>
       <tr align="center">
         <td>13523098</td>
         <td>Muhammad Adha Ridwan</td>
         <td align="center" >
           <div style="margin-right: 20px;">
           <a href="https://github.com/adharidwan" ><img src="https://avatars.githubusercontent.com/u/140234882?v=4" width="48px;" alt=""/>
             <br/> <sub><b> @adharidwan </b></sub></a><br/>
           </div>
         </td>
       </tr>
       <tr align="center">
         <td>13523118</td>
         <td>Farrel Athalla Putra</td>
         <td align="center" >
           <div style="margin-right: 20px;">
           <a href="https://github.com/farrelathalla" ><img src="https://avatars.githubusercontent.com/u/130957219?v=4" width="48px;" alt=""/>
             <br/> <sub><b> @farrelathalla </b></sub></a><br/>
           </div>
         </td>
       </tr>
     </table>
   </strong>
 </div>

<div align="center">
  <h3 align="center"> Tech Stacks </h3>

  <p align="center">

[![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)][python-url]

  </p>
</div>

---

### Deskripsi

Repository ini dibuat untuk memenuhi Tugas Besar Mata Kuliah Teori Bahasa Formal dan Otomata (IF2224) 2024/2025. Proyek ini merupakan implementasi **PASCAL-S Compiler** yang akan dikembangkan secara bertahap.

#### **Milestone 1: Lexical Analysis**

Tahap pertama berfokus pada pengembangan **Lexical Analyzer** yang berfungsi untuk melakukan tokenisasi kode sumber bahasa PASCAL-S menggunakan pendekatan Deterministic Finite Automaton (DFA).

**Komponen yang diimplementasikan:**
1. **DFA (Deterministic Finite Automaton)** - Mesin state untuk pengenalan pola token
2. **Lexer** - Penganalisis leksikal yang mengubah kode sumber menjadi stream of tokens
3. **Token Generator** - Pembangkit token berdasarkan aturan DFA
4. **Rule-based Processing** - Pemrosesan berbasis aturan transisi dari file `dfa-rules.txt`

#### **Milestone 2: Syntax Analysis (Parser)**

Tahap kedua berfokus pada pengembangan **Syntax Analyzer (Parser)** berbasis **recursive descent** yang memeriksa urutan token hasil proses lexical analysis dan membangun parse tree/AST sesuai dengan grammar bahasa PASCAL-S.

**Komponen yang diimplementasikan:**
1. **Abstraksi Grammar & AST** - Representasi struktur program PASCAL-S menggunakan node terminal dan non-terminal pada `ast.py` berdasarkan spesifikasi grammar EBNF.
2. **Recursive Descent Parser** - Implementasi fungsi-fungsi parsing rekursif (top-down, satu fungsi per non-terminal) pada `parser.py` sesuai dengan definisi grammar EBNF.
3. **Error Handling Sintaks** - Kelas `SyntaxError` yang memberikan pesan kesalahan beserta informasi baris untuk memudahkan debugging.
4. **Parse Tree Visualization** - Pembangunan dan pencetakan parse tree dalam bentuk hierarki teks berdasarkan AST yang dihasilkan.

> [!TIP]
> Milestone selanjutnya setelah Syntax Analysis akan mencakup Semantic Analysis dan Code Generation untuk melengkapi compiler PASCAL-S.

---

### Preview

<p align="center">
    <img width="100%" src="https://github.com/user-attachments/assets/86695ab3-f917-430d-97c5-eae2255de686" />
</p>

---

### Installation <a name="install"></a>

> [!NOTE]
> Sebelum memulai, install dependencies terlebih dahulu pada pranala berikut :D
> - [**Git**](git-url) - 2.47.0 or later
> - [**Python**](python-url) - 3.13.0 or later
> - [**uv**](uv-url) - 0.9.4 or later

### Initialization

- **Clone repository**

  ```bash
  git clone https://github.com/zirachw/RSP-Tubes-IF2224.git
  ```

- **Navigasi ke project directory**

  ```bash
  cd RSP-Tubes-IF2224
  ```

- **Buat virtual environment dengan uv**

  ```bash
  uv venv
  ```

- **Aktifkan venv**

  ```bash
  # Windows:
  .venv\Scripts\activate

  # macOS/Linux:
  source .venv/bin/activate
  ```

- **Install Dependency Program**

  ```bash
  uv sync
  ```

---

### Usage <a name="usage"></a>

<br>

**Jalankan program syntax analyzer:**

```bash
# Format umum:
uv run -m src.main --<milestone> <filename.pas>

# Contoh:
uv run -m src.main --milestone-2 1.pas
```

**Parameter:**
- `--<milestone>`: Menentukan milestone/fase testing (misal: `--milestone-2`)
- `<filename.pas>`: Nama file PASCAL source code yang akan dianalisis (harus berekstensi `.pas`)

**Contoh input file** (`test/milestone-2/input/1.pas`):
```pascal
program HelloWorld;
begin
  writeln('Hello, World!');
end.
```

**Output:**
Program akan menampilkan parse tree berdasarkan grammar yang telah didefinisikan.

---

### Struktur Folder

```
.
└── RSP-Tubes-IF2224
    ├── README.md
    ├── doc
    |   ├── Laporan-1-RSP.pdf
    │   └── Laporan-2-RSP.pdf
    ├── format.bat
    ├── format.sh
    ├── pyproject.toml
    ├── src
    │   ├── ast.py
    │   ├── dfa-rules.txt
    │   ├── dfa.py
    │   ├── lexer.py
    │   ├── main.py
    │   ├── parser.py
    │   └── tokens.py
    ├── test
    │   ├── milestone-1
    │   │   ├── input
    │   │   │   └── *.pas
    │   │   └── output
    │   │       └── output*.txt
    │   └── milestone-2
    │       ├── input
    │       │   └── *.pas
    │       └── output
    │           └── output*.txt
    └── uv.lock
```

---

### Pembagian Tugas

<div align="center">
<table>
<tr>
<th>Nama</th>
<th>NIM</th>
<th>Workload</th>
<th>Persentase</th>
</tr>
<tr>
<td>Razi Rachman Widyadhana</td>
<td>13523004</td>
<td>
  <code>ast.py</code><br/>
  <code>parser.py</code><br/>
  Abstraksi grammar<br/>
  Laporan (Bab I dan III)
</td>
<td>25%</td>
</tr>
<tr>
<td>Nayaka Ghana Subrata</td>
<td>13523090</td>
<td>
  <code>main.py</code><br/>
  <code>parser.py</code><br/>
  Laporan (Bab III dan IV)<br/>
  Abstraksi grammar<br/>
  Generasi Test Case
</td>
<td>25%</td>
</tr>
<tr>
<td>Muhammad Adha Ridwan</td>
<td>13523098</td>
<td>
  <code>parser.py</code><br/>
  Abstraksi grammar<br/>
  Laporan (Bab II)
</td>
<td>25%</td>
</tr>
<tr>
<td>Farrel Athalla Putra</td>
<td>13523118</td>
<td>
  <code>__str__</code> pada <code>ast.py</code><br/>
  Abstraksi grammar<br/>
  Laporan (Bab V)
</td>
<td>25%</td>
</tr>
</table>
</div>

<h3 align="center">
RSP • © 2025 • 13523004 - 13523090 - 13523098 - 13523118
</h3>

<!-- MARKDOWN LINKS & IMAGES -->
[git-url]: https://git-scm.com/
[python-url]: https://www.python.org/
[uv-url]: https://docs.astral.sh/uv/getting-started/installation/


