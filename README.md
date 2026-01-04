# Pydantic for FastAPI

This repository contains a **hands-on introduction to core Pydantic concepts**, learned specifically as a **foundation for building APIs with FastAPI**.

FastAPI relies heavily on Pydantic for **data validation, parsing, serialization, and schema generation**.  
Understanding Pydantic properly makes FastAPI development much easier, cleaner, and safer.

This repo focuses on the **most important Pydantic features** that are commonly used while building real-world APIs.

---

## 📌 Why Pydantic is Important for FastAPI

FastAPI uses Pydantic internally to:

- Validate incoming request data
- Convert JSON into strongly-typed Python objects
- Serialize Python objects into JSON responses
- Generate automatic OpenAPI / Swagger documentation
- Enforce strict and predictable API schemas

If you understand Pydantic well, you automatically understand **how FastAPI handles data**.

---

## 📂 Repository Structure

Each file in this repository focuses on **one core Pydantic concept**:

| File Name | Concept Covered |
|---------|----------------|
| `1_pydantic_basics.py` | BaseModel and basic type validation |
| `2_field_validators.py` | Field-level custom validation |
| `3_model_validators.py` | Model-level (multi-field) validation |
| `4_computed_fields.py` | Derived / computed fields |
| `5_nested_models.py` | Nested and structured schemas |
| `6_serialization.py` | Model serialization and JSON output |

---

## 🚀 Concepts Covered

### 1️⃣ Pydantic Basics (BaseModel)
Pydantic models are Python classes that inherit from `BaseModel`.  
Fields are defined using Python type hints and validated automatically.

### 2️⃣ Field Validators
Custom validation logic for individual fields to enforce business rules.

### 3️⃣ Model Validators
Validation involving multiple fields together.

### 4️⃣ Computed Fields
Derived values calculated from existing fields.

### 5️⃣ Nested Models
Structured schemas using nested Pydantic models.

### 6️⃣ Serialization
Convert models into dictionaries or JSON for API responses.

---

## 🧪 How to Run

```bash
git clone https://github.com/saikat37/pydantic-for-fastapi.git
pip install pydantic
python 1_pydantic_basics.py
```

---

## 🎯 Goal of This Repository

To build a **strong foundation in Pydantic** for creating **clean, validated FastAPI APIs**.

---


## 🙌 Author

Saikat Santra
