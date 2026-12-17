import app.models

from app.core.database import Base

for table_name, table in Base.metadata.tables.items():
    print(f"\nTable : {table_name}")

    for column in table.columns:
        print(f"  - {column.name} : {column.type}")