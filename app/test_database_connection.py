from app.database.database import engine


connection = engine.connect()

print("connection is successful")

connection.close()