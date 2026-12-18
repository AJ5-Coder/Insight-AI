import ollama
import json

MODEL_NAME = "qwen2.5:1.5b"


def understand_question(question, df):

    categories = df["category"].unique().tolist()
    products = df["product"].unique().tolist()
    regions = df["region"].unique().tolist()

    prompt = f"""
Translate business questions into JSON queries.

Available categories: {categories}
Available products: {products}
Available regions: {regions}

Allowed actions: sales, summary, unknown
Allowed filter columns: product, category, region, date
Allowed metrics: quantity, revenue, both
Allowed grouping: product, category, region, date, null
Allowed sorting: asc, desc, null

Examples:

Question: How many laptops were sold in North?
Answer:
{{
    "action": "sales",
    "filters": [
        {{"column": "product", "value": "Laptop"}},
        {{"column": "region", "value": "North"}}
    ],
    "metric": "quantity",
    "group_by": null,
    "sort": null
}}

Question: Show electronics sales.
Answer:
{{
    "action": "sales",
    "filters": [
        {{"column": "category", "value": "Electronics"}}
    ],
    "metric": "both",
    "group_by": null,
    "sort": null
}}

Question: Which product generated the most revenue?
Answer:
{{
    "action": "sales",
    "filters": [],
    "metric": "revenue",
    "group_by": "product",
    "sort": "desc"
}}

Question: Show revenue by region.
Answer:
{{
    "action": "sales",
    "filters": [],
    "metric": "revenue",
    "group_by": "region",
    "sort": null
}}

Question: What is the total revenue?
Answer:
{{
    "action": "sales",
    "filters": [],
    "metric": "revenue",
    "group_by": null,
    "sort": null
}}

Question: Who is the CEO?
Answer:
{{
    "action": "unknown",
    "filters": [],
    "metric": null,
    "group_by": null,
    "sort": null
}}

Return only JSON.
Do not calculate anything.
Do not invent filter values.
Use both for unspecified sales metrics.
Use unknown for unsupported questions.
Always include all five fields.

Question: {question}
"""

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        format="json",
        options={
            "temperature": 0,
            "num_ctx": 2048,
            "num_predict": 250
        }
    )

    return json.loads(response["message"]["content"])