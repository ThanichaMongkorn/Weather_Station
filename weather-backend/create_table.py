# create_tables.py
from database import Base, engine
import model  # import class ของ SQLAlchemy ทั้งหมด

Base.metadata.create_all(bind=engine)
print("Tables created successfully!")
