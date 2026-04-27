from pymongo import UpdateOne
import openai

openai.api_key = "YOUR_API_KEY"

def generate_migration_script(schema_suggestion):
    prompt = f"""
    Based on this schema suggestion:
    {schema_suggestion}

    Generate Python code using pymongo bulk_write to:
    - Normalize fields
    - Fill missing values
    - Fix types
    """

    response = openai.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content


def apply_migration(col):
    operations = []

    for doc in col.find():
        update = {}

        # Example normalization (customize)
        if "age" in doc and isinstance(doc["age"], str):
            update["age"] = int(doc["age"])

        if update:
            operations.append(
                UpdateOne({"_id": doc["_id"]}, {"$set": update})
            )

    if operations:
        col.bulk_write(operations)
        print(f"Updated {len(operations)} documents")