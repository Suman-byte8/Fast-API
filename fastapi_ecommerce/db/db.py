from sqlalchemy import create_engine
from sqlalchemy. orm import sessionmaker, declarative_base


SQLALCHEMY_DATABASE_URL = "postgresql://postgres:admin123@localhost:5432/fastapi_ecommerce"

engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def create_table():
    # Import models here to register them with Base.metadata
    from app.models.models import Book
    Base.metadata.create_all(bind=engine)


if __name__ == "__main__":
    print("Creating tables...")
    create_table()
    print("Tables created successfully.")

