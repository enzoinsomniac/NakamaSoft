from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

SERVER = r"DESKTOP-142S8ES\SQLEXPRESS" #Server del SQLExpress, cambiar por el que tenes
DATABASE = "NakamaSoft"

CONNECTION_STRING = (
    f"mssql+pyodbc://@{SERVER}/{DATABASE}"
    "?driver=ODBC+Driver+17+for+SQL+Server&trusted_connection=yes"
)

engine = create_engine(CONNECTION_STRING, echo=True)
SessionLocal = sessionmaker(bind=engine)

def get_session():
    return SessionLocal()