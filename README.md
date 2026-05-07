# OpenAI SDK Examples

Project ini berisi contoh penggunaan OpenAI Python SDK dengan provider OpenRouter. Ada dua contoh program:

- `chatbot/main.py`: chatbot customer service Samsung berbasis context.
- `pipeline/main.py`: pipeline rekomendasi rakitan PC dengan structured output.

## Kebutuhan

- Python 3.13 atau lebih baru
- `uv`
- API key OpenRouter

## Instalasi

Clone atau buka folder project, lalu install dependency:

```bash
uv sync
```

Project memakai dependency berikut:

- `openai`
- `dotenv`
- `tabulate`
- `pydantic` untuk structured output di `pipeline/main.py`

Jika `pydantic` belum ada di environment, tambahkan:

```bash
uv add pydantic
```

## Konfigurasi Environment

Buat file `.env` di root project:

```env
OPENROUTER_BASE_URL=https://openrouter.ai/api/v1
OPENROUTER_API_KEY=isi_api_key_openrouter
OPENROUTER_MODEL=gpt-4o
```

Catatan: kode saat ini membaca `OPENROUTER_MODEL`, tetapi request model masih hardcoded memakai `gpt-4o`.

## Menjalankan Chatbot

```bash
uv run python chatbot/main.py
```

Program akan meminta input:

```text
User:
```

Chatbot akan menjawab dalam bahasa Indonesia formal sebagai customer service Samsung. Jawaban dibatasi hanya dari context internal tentang Samsung Galaxy S30.

## Menjalankan Pipeline Rekomendasi PC

```bash
uv run python pipeline/main.py
```

Masukkan kebutuhan atau budget, misalnya:

```text
User: Rekomendasikan rakitan PC untuk gaming budget 12 juta
```

Program akan menghasilkan:

- budget
- beberapa opsi build
- tabel komponen
- kelebihan dan kekurangan
- rekomendasi akhir

## Struktur Project

```text
.
├── chatbot/
│   └── main.py
├── pipeline/
│   └── main.py
├── pyproject.toml
├── uv.lock
└── README.md
```

## Catatan Pengembangan

- Validasi `.env` dilakukan saat program mulai.
- Kedua program memakai `OpenAI(api_key=..., base_url=...)` agar bisa mengarah ke OpenRouter.
- `pipeline/main.py` memakai `client.chat.completions.parse()` dan model Pydantic untuk memastikan response punya struktur yang konsisten.
