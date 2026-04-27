# 🚀 AI Schema Validator & Migration Generator for MongoDB

## 📌 Overview

This project builds an **AI-powered schema analysis and migration tool** for MongoDB.

It:

* Infers schema from existing data
* Detects inconsistencies (types, nulls, distributions)
* Uses LLM to suggest improved JSON schema
* Generates migration scripts
* Applies bulk updates to normalize data

👉 Helps clean and standardize messy NoSQL data.

---

## 🧠 How It Works

1. **Schema Inference**

   * Sample documents from MongoDB
   * Identify field types and frequency

2. **AI Schema Suggestion**

   * Generate JSON schema using LLM
   * Suggest required fields and enums

3. **Migration Generation**

   * Create Python scripts for data normalization

4. **Apply Migration**

   * Bulk update documents using `bulk_write`

---

## 📂 Project Structure

```bash id="c2j5n9"
ai-mongodb-schema-validator/
│── main.py        # Main execution
│── db.py          # MongoDB connection
│── schema.py      # Schema inference + AI suggestion
│── migrate.py     # Migration logic
│── requirements.txt
│── README.md
```

---

## ⚙️ Installation

```bash id="q8r2k7"
pip install -r requirements.txt
```

---

## ▶️ Run Project

```bash id="f1t9p3"
python main.py
```

---

## 🧪 Example Input Data

```json id="b7m2x1"
{ "name": "John", "age": "25" }
{ "name": "Alice", "age": 30 }
{ "name": "Bob", "age": null }
```

---

## 🧾 Example Output

### Inferred Schema

```bash id="r9k3m5"
{
  "age:str": 1,
  "age:int": 1,
  "age:NoneType": 1
}
```

### Suggested Fix

* Convert all `age` to integer
* Make `age` required
* Handle null values

---

## 🧠 Real Use Case

If you're working with:

* E-commerce data
* User analytics
* Logs / event tracking

👉 This tool helps:

* Clean inconsistent data
* Enforce schema rules
* Prepare data for analytics / ML

---

## 🛠️ Tech Stack

* Python
* MongoDB
* PyMongo
* OpenAI API

---

## 🔥 Future Improvements

* 📊 Null rate & distribution analysis
* 🔐 Auto-apply MongoDB JSON Schema validation
* 📈 Dashboard for schema insights
* 🌐 FastAPI interface
* 🔄 Versioned migrations

---

## 💡 Key Idea

> Analyze → Suggest → Migrate
> to bring structure into unstructured data

---

## 📜 License

MIT License
