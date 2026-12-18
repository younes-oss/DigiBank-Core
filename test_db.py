
from sqlalchemy import text
from app.core.database import engine

try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT version()"))
        print("Connexion reussie ")
        print(result.scalar())

except Exception as e:
    print("Erreur de connexion :", e)

finally:
    engine.dispose()
