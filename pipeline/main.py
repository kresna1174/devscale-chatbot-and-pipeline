import os

from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel
from tabulate import tabulate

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

class Component(BaseModel):
    name: str
    price: int
    description: str
    function: str

class BuildOption(BaseModel):
    title: str
    total_price: int
    components: list[Component]
    pros: list[str]
    cons: list[str]
    best_for: str

class PCComparison(BaseModel):
    budget: int
    options: list[BuildOption]
    recommendation: str

SYSTEM_PROPMT = f"""
kamu adalah seorang teknisi pc yang sangat ahli, kamu akan membantu memberi saran untuk merakit pc dengan budget yang diberikan oleh user, kamu akan memberikan rekomendasi komponen pc yang sesuai dengan budget dan kebutuhan user
"""

user_input = input("User: ")

completion = client.chat.completions.parse(
    model="gpt-4o",
    messages=[
        {"role": "system", "content": SYSTEM_PROPMT},
        {"role": "user", "content": user_input}
    ],
    response_format=PCComparison,
)

parsed_response = completion.choices[0].message.parsed
print(f"\nBUDGET: Rp {parsed_response.budget:,}\n")

for parsed in parsed_response.options:
    print("=" * 80)
    print(f"BUILD: {parsed.title}")
    print(f"TOTAL PRICE: Rp {parsed.total_price:,}")
    print(f"BEST FOR: {parsed.best_for}")
    print()

    table_data = []

    for component in parsed.components:
        table_data.append([
            component.name,
            f"Rp {component.price:,}",
            component.function,
            component.description,
        ])

    print(
        tabulate(
            table_data,
            headers=["Component", "Price", "Function", "Description"],
            tablefmt="grid",
        )
    )

    print()
    print("PROS:")
    for pro in parsed.pros:
        print(f"  {pro}")

    print()
    print("CONS:")
    for con in parsed.cons:
        print(f"  {con}")

    print("=" * 80)
    print()

print("recommendation:", parsed_response.recommendation)

