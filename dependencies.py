from database import sessionloacal

def get_db():
    db = sessionloacal()
    try:
        yield db
    finally:
        db.close()