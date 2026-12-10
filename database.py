
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy.engine import URL


connection_url = URL.create(
    drivername="mysql+pymysql",
    username="root",
    password="your_password",
    host="localhost",
    port=3306,
    database="farmers_db"
)


engine = create_engine(connection_url)
sessionloacal = sessionmaker(bind=engine)
Base = declarative_base()

