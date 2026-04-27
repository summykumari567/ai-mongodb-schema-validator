from db import get_collection
from schema import infer_schema, suggest_schema
from migrate import generate_migration_script, apply_migration

def main():
    col = get_collection()

    print("🔍 Inferring schema...")
    field_types = infer_schema(col)

    print("\n📊 Field Types:")
    print(field_types)

    print("\n🤖 Generating schema suggestion...")
    schema_suggestion = suggest_schema(field_types)
    print(schema_suggestion)

    print("\n⚙️ Generating migration script...")
    migration_code = generate_migration_script(schema_suggestion)
    print(migration_code)

    print("\n🚀 Applying migration...")
    apply_migration(col)


if __name__ == "__main__":
    main()