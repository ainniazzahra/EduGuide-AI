<div align="center">

# 🎓 EduGuide AI

**Asisten belajar berbasis AI yang mengubah PDF membosankan jadi pengalaman belajar interaktif.**

![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.32+-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-0.2+-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)
![LangSmith](https://img.shields.io/badge/LangSmith-Tracing_&_Monitoring-green?style=for-the-badge)
![Groq](https://img.shields.io/badge/Groq-LLaMA_3.1-F54D27?style=for-the-badge)

</div>

---

## Apa Ini

EduGuide AI adalah aplikasi web yang dibangun pakai Streamlit, dirancang buat pelajar yang capek baca PDF panjang sendirian tanpa arah. Upload file PDF materi kuliah, modul, buku, atau dokumen apapun, lalu biarkan model **LLaMA 3.1** (via Groq API) yang kerja keras. 4 fitur utama tersedia langsung tanpa konfigurasi ribet.

Teknologi yang dipakai:  LangChain digunakan untuk membangun logika AI , LangGraph untuk kerangka workflow (siap dikembangkan),LangSmith digunakan untuk melakukan monitoring dan evaluasi 
terhadap aplikasi yang telah dibuatdan Groq sebagai inference engine yang ngebut banget.

---

## Fitur Utama

| Fitur | Deskripsi |
|---|---|
| 📝 **Ringkasan** | Kompres isi PDF jadi ringkasan padat yang masuk akal |
| 💬 **Tanya Jawab** | Tanya apapun tentang isi dokumen, dijawab berbasis konteks |
| 🧠 **Quiz** | Generate 5 soal pilihan ganda otomatis dari materi |
| 🔍 **Rekomendasi** | Dapat saran topik lanjutan yang relevan untuk dipelajari |

---

## Screenshot

### Home
![Home](assets/home.png)

### Ringkasan
![Summary](assets/summary.png)

### Tanya Jawab
![QA](assets/qa.png)

### Quiz
![Quiz](assets/quiz.png)

### Rekomendasi
![Recommendation](assets/recommendation.png)

### Upload PDF
![Upload](assets/upload.png)


> Tampilan aplikasi saat dijalankan di browser lokal.

### Halaman Utama & Upload PDF

```
┌─────────────────────────────────────────────────────────┐
│                                                         │
│              🎓  EduGuide AI                            │
│     Upload PDF materi belajarmu dan biarkan AI          │
│              membantumu memahaminya                     │
│                                                         │
│  ┌─────────────────────────────────────────────────┐   │
│  │  📄 Upload PDF                                  │   │
│  │  ┌ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ┐  │   │
│  │     Drag and drop file here                    │   │
│  │  │         Browse files                      │  │   │
│  │  └ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ┘  │   │
│  └─────────────────────────────────────────────────┘   │
│                                                         │
└─────────────────────────────────────────────────────────┘
  Background: gradient gelap #0f0c29 → #302b63 → #24243e
```

### Setelah PDF Berhasil Dimuat

```
┌─────────────────────────────────────────────────────────┐
│  ✅  PDF berhasil dimuat — 12,450 karakter               │
│                                                         │
│  ┌─────────────────────────────────────────────────┐   │
│  │  🛠️ Pilih Fitur                                 │   │
│  │  ┌───────────────────────────────────────────┐  │   │
│  │  │  📝  Ringkasan                        ▼   │  │   │
│  │  └───────────────────────────────────────────┘  │   │
│  │                                                  │   │
│  │  [ 📝 Buat Ringkasan ]                          │   │
│  └─────────────────────────────────────────────────┘   │
│                                                         │
│  ┌──────────────────────────────────────────────────┐  │
│  ║  Materi ini membahas konsep dasar...             ║  │
│  ║  Terdapat tiga poin utama yang perlu...          ║  │
│  ╚══════════════════════════════════════════════════╝  │
└─────────────────────────────────────────────────────────┘
```

### Mode Tanya Jawab

```
┌─────────────────────────────────────────────────────────┐
│  💬 Masukkan pertanyaan                                  │
│  ┌───────────────────────────────────────────────────┐  │
│  │  Apa perbedaan antara supervised dan...           │  │
│  └───────────────────────────────────────────────────┘  │
│                                                          │
│  [ Jawab ]                                               │
│                                                          │
│  ┌─────────────────────────────────────────────────┐   │
│  ║  Berdasarkan materi yang diberikan...           ║   │
│  ╚═════════════════════════════════════════════════╝   │
└─────────────────────────────────────────────────────────┘
```

---

## Cara Menjalankan

### Prasyarat

- Python **3.9** atau lebih baru
- Akun [Groq](https://console.groq.com) (gratis, untuk dapat API key)
- Akun [LangSmith](https://smith.langchain.com) (gratis, untuk tracing dan monitoring LLM)
- Git (opsional, kalau clone dari repo)

---

### Langkah 1: Clone atau Ekstrak Project

```bash
# Kalau dari Git
git clone https://github.com/username/EduGuide-AI.git
cd EduGuide-AI

# Kalau dari ZIP, ekstrak dulu lalu masuk ke folder-nya
cd EduGuide-AI
```

### Langkah 2: Buat Virtual Environment

Sangat disarankan agar dependency tidak bentrok dengan project Python lain di sistemmu.

```bash
python -m venv .venv
```

Aktifkan environment-nya:

```bash
# Windows (Command Prompt)
.venv\Scripts\activate

# Windows (PowerShell)
.venv\Scripts\Activate.ps1

# macOS / Linux
source .venv/bin/activate
```

Kalau berhasil, nama environment akan muncul di awal baris terminal: `(.venv)`.

### Langkah 3: Install Semua Dependency

```bash
pip install -r requirements.txt
```

Proses ini menginstall: Streamlit, LangChain, LangChain-Groq, LangGraph, LangSmith, PyPDF, dan python-dotenv.

### Langkah 4: Konfigurasi API Key

Buat file `.env` di root project (sejajar dengan `app.py`):

```bash
# macOS / Linux
cp .env.example .env

# Windows
copy .env.example .env
```

Buka file `.env` lalu isi dengan API key-mu:

```env
GROQ_API_KEY=gsk_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

# Untuk tracing dan monitoring via LangSmith
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=EduGuideAI
LANGSMITH_API_KEY=XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
```

Cara dapat `GROQ_API_KEY`:
1. Daftar atau login di [console.groq.com](https://console.groq.com/keys)
2. Klik **"Create API Key"**
3. Copy key-nya dan paste ke file `.env`

Cara dapat `LANGSMITH_API_KEY`:
1. Daftar atau login di [smith.langchain.com](https://smith.langchain.com)
2. Masuk ke **Settings → API Keys**
3. Klik **"Create API Key"**, copy lalu paste ke file `.env`
4. Setelah aplikasi berjalan, semua trace LLM bisa dipantau langsung dari dashboard LangSmith

> ⚠️ **Penting**: Jangan pernah commit file `.env` ke GitHub. File ini sudah ada di `.gitignore` secara default.

### Langkah 5: Jalankan Aplikasi

```bash
streamlit run app.py
```

Browser akan otomatis terbuka di `http://localhost:8501`. Kalau tidak terbuka sendiri, buka manual di browser.

---

## Struktur Project

```
EduGuide-AI/
│
├── app.py                      # Entry point utama Streamlit
│
├── chains/                     # Logic pemrosesan per fitur
│   ├── summary_chain.py        # Fitur Ringkasan
│   ├── qa_chain.py             # Fitur Tanya Jawab
│   ├── quiz_chain.py           # Fitur Quiz
│   └── recommendation_chain.py # Fitur Rekomendasi
│
├── prompts/
│   └── prompts.py              # Semua template prompt LLM
│
├── utils/
│   ├── llm.py                  # Inisialisasi model LLaMA via Groq
│   └── pdf_loader.py           # Ekstraksi teks dari PDF
│
├── graph/
│   └── workflow.py             # Kerangka LangGraph (pengembangan lanjutan)
│
├── requirements.txt            # Daftar dependency Python
└── .env                        # API key (buat sendiri, jangan di-commit!)
```

---

## Stack Teknologi

| Komponen | Library | Versi |
|---|---|---|
| UI Framework | Streamlit | ≥ 1.32 |
| LLM Orchestration | LangChain | ≥ 0.2.0 |
| AI Model | LLaMA 3.1 8B Instant | via Groq |
| Workflow Engine | LangGraph | ≥ 0.1.0 |
| PDF Processing | PyPDF | ≥ 4.0.0 |
| Tracing & Monitoring | LangSmith | ≥ 0.1.0 |

---

## Troubleshooting

**PDF tidak terbaca / teks kosong**
PDF berbasis gambar (hasil scan) tidak bisa diekstrak teksnya secara langsung. Gunakan PDF yang punya lapisan teks asli, bukan hasil foto atau scan tanpa OCR.

**Error `GROQ_API_KEY tidak ditemukan`**
Pastikan file `.env` ada di folder root project dan isinya benar. Cek juga virtual environment sudah aktif saat menjalankan aplikasi.

**Module not found saat install**
Coba upgrade pip dulu: `pip install --upgrade pip`, lalu ulangi `pip install -r requirements.txt`.

**Port 8501 sudah terpakai**
Jalankan di port lain: `streamlit run app.py --server.port 8502`

---

## Catatan Keamanan

- File `.env` yang berisi API key **tidak boleh** diunggah ke repository publik apapun
- Kalau key pernah bocor atau terekspos, segera revoke dan buat key baru di [Groq Console](https://console.groq.com/keys)
- Model yang dipakai (`llama-3.1-8b-instant`) punya limit konteks 131.072 token di tier gratis Groq

