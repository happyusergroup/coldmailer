from sqlalchemy import text

from app.db.database import engine

try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT version();"))
        print("\n✅ Подключение успешно!\n")
        print(result.scalar())
except Exception as e:
    print("\n❌ Ошибка подключения:\n")
    print(e)
