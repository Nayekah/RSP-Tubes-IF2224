# RSP-Tubes-IF2224
> Program Lexical Analyzer untuk bahasa PASCAL-S menggunakan Deterministic Finite Automaton (DFA) dengan Bahasa Python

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

Tahap pertama ini berfokus pada pengembangan **Lexical Analyzer** yang berfungsi untuk melakukan tokenisasi kode sumber bahasa PASCAL-S menggunakan pendekatan Deterministic Finite Automaton (DFA).

**Komponen yang diimplementasikan:**
1. **DFA (Deterministic Finite Automaton)** - Mesin state untuk pengenalan pola token
2. **Lexer** - Penganalisis leksikal yang mengubah kode sumber menjadi stream of tokens
3. **Token Generator** - Pembangkit token berdasarkan aturan DFA
4. **Rule-based Processing** - Pemrosesan berbasis aturan transisi dari file `dfa-rules.txt`

> [!TIP]
> Milestone selanjutnya akan mencakup Syntax Analysis (Parser), Semantic Analysis, dan Code Generation untuk melengkapi compiler PASCAL-S.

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

**Buat file [dfa-rules.txt](src/dfa-rules.txt) berisi aturan transisi DFA dengan format:**
```
<current_state> <input_character> <next_state>
```

Contoh:
```
S0 a S1
S1 b S2
S2 c S3_ACCEPT
```

**Jalankan program lexical analyzer:**

```bash
# Format umum:
uv run -m src.main --<milestone> <filename.pas>

# Contoh:
uv run -m src.main --milestone-1 1.pas
```

**Parameter:**
- `--<milestone>`: Menentukan milestone/fase testing (misal: `--milestone-1`)
- `<filename.pas>`: Nama file PASCAL source code yang akan dianalisis (harus berekstensi `.pas`)

**Contoh input file** (`test/milestone-1/input/1.pas`):
```pascal
program HelloWorld;
begin
  writeln('Hello, World!');
end.
```

**Output:**
Program akan menampilkan daftar token yang dikenali beserta jenisnya.

---

### Struktur Folder

```
└── RSP-Tubes-IF2224/
    ├── .gitignore
    ├── .python-version
    ├── .yapfrc
    ├── pyproject.toml
    ├── README.md
    ├── uv.lock
    ├── main.py
    ├── format.bat
    ├── format.sh
    │
    ├── src/
    │   ├── main.py              # Entry point program
    │   ├── dfa.py               # Implementasi DFA
    │   ├── lexer.py             # Implementasi Lexer
    │   ├── tokens.py            # Definisi Token
    │   ├── dfa-rules.txt        # Aturan transisi DFA
    │   └── __pycache__/
    │
    ├── test/
    │   └── milestone-1/
    │       ├── input/           # File test case (.pas)
    │       │   ├── 1.pas
    │       │   ├── 2.pas
    │       │   └── ...
    │       └── output/          # Expected output
    │           ├── output1.txt
    │           ├── output2.txt
    │           └── ...
    │
    ├── doc/                     # Dokumentasi laporan
    │
    └── .venv/                   # Virtual environment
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
  <code>dfa.py</code><br/>
  Diagram DFA<br/>
  Laporan (Bab I dan III)
</td>
<td>25%</td>
</tr>
<tr>
<td>Nayaka Ghana Subrata</td>
<td>13523090</td>
<td>
  <code>lexer.py</code><br/>
  Diagram DFA<br/>
  Laporan (Bab IV)<br/>
  Generasi Test Case
</td>
<td>25%</td>
</tr>
<tr>
<td>Muhammad Adha Ridwan</td>
<td>13523098</td>
<td>
  <code>tokens.py</code><br/>
  <code>main.py</code><br/>
  Diagram DFA<br/>
  Laporan (Bab V)
</td>
<td>25%</td>
</tr>
<tr>
<td>Farrel Athalla Putra</td>
<td>13523118</td>
<td>
  <code>dfa-rules.txt</code><br/>
  Diagram DFA<br/>
  Laporan (Bab II)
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


