from db.db import create_table

def main():
    print("Creating database tables...")
    create_table()
    print("Database tables created successfully!")


if __name__ == "__main__":
    main()
