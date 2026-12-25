from database import get_db

def get_all_destinations():
    db = get_db()
    response = db.table("destination").select("*").execute()
    return response.data


def search_destinations(keyword):
    db = get_db()

    response = (
        db.table("destination")
        .select("*")
        .ilike("name", f"%{keyword}%")
        .execute()
    )

    return response.data