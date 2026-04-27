from collections import Counter
import openai

openai.api_key = "YOUR_API_KEY"

def infer_schema(col, sample_size=1000):
    docs = list(col.aggregate([{"$sample": {"size": sample_size}}]))
    field_types = Counter()

    for doc in docs:
        for k, v in doc.items():
            field_types[f"{k}:{type(v).__name__}"] += 1

    return dict(field_types)


def suggest_schema(field_types):
    prompt = f"""
    Given MongoDB field stats:
    {field_types}

    Suggest:
    1. JSON Schema validation
    2. Required fields
    3. Enums if applicable
    4. Data normalization suggestions
    """

    response = openai.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content