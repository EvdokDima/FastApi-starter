from sqlalchemy.orm import declarative_base

Base = declarative_base()

# Here you can import all db models to Base knows about models
# from app.db.models.user import User