from database import get_db

db = get_db()

response = db.table("destination").select("*").execute()

print(response.data)