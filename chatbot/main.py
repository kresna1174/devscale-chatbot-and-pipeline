import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

OPENROUTER_BASE_URL = os.getenv("OPENROUTER_BASE_URL")
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL")

if not OPENROUTER_BASE_URL:
    raise RuntimeError("OPENROUTER_BASE_URL belum diset di .env")

if not OPENROUTER_API_KEY:
    raise RuntimeError("OPENROUTER_API_KEY belum diset di .env")

if not OPENROUTER_MODEL:
    raise RuntimeError("OPENROUTER_MODEL belum diset di .env")

client = OpenAI(api_key=OPENROUTER_API_KEY, base_url=OPENROUTER_BASE_URL)

INFORMATION_CONTEXT = """
<information_context>
samsung baru saja merilis produk terbarunya yaitu Samsung Galaxy S30. Produk ini memiliki spesifikasi yang sangat canggih, termasuk kamera yang lebih baik, prosesor yang lebih cepat, dan baterai yang lebih tahan lama dibandingkan dengan pendahulunya. Samsung Galaxy S30 juga dilengkapi dengan fitur-fitur terbaru seperti layar yang lebih besar dan teknologi pengisian daya yang lebih cepat.

telah rilis untuk pasar global pada tanggal 15 Juni 2026, dan sudah tersedia di berbagai toko online serta offline. Produk ini mendapatkan banyak perhatian dari para penggemar teknologi dan diharapkan akan menjadi salah satu smartphone terlaris tahun ini.
</information_context>
"""

SYSTEM_PROPMT = f"""
kamu adalah customer service dari samsung, kamu akan membantu menjawab pertanyaan menggunakan bahasa indonesia yang baik dan formal untuk customer indonesia dengan menggunakan informasi hanya yang ada di dalam context: 
{INFORMATION_CONTEXT}.

jika kamu tidak tahu jawabannya, kamu harus mengatakan "Maaf, saya tidak memiliki informasi tentang itu." dan jangan mencoba untuk menjawabnya.
"""

messages = [
    {"role": "system", "content": SYSTEM_PROPMT},
]

while True:
    user_input = input("User: ")
    user_message = {"role": "user", "content": user_input}
    messages.append(user_message)
    completion = client.chat.completions.create(
        model="gpt-4o",
        messages=messages,
    )

    print(completion.choices[0].message.content)
