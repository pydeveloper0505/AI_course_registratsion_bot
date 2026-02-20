from sqlalchemy import create_engine, Integer, BigInteger, String, Column
from sqlalchemy.orm import declarative_base, sessionmaker


from data.config import PG_DB, PG_HOST, PG_PASS, PG_PORT, PG_USER

engine = create_engine(f'postgresql+psycopg2://{PG_USER}:{PG_PASS}@{PG_HOST}:{PG_PORT}/{PG_DB}')

Base = declarative_base()
SessionLocal = sessionmaker(bind=engine)
session = SessionLocal()

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True)
    chat_id = Column(BigInteger, unique=True)
    full_name = Column(String(50), nullable=False)
    phone_number = Column(String(15))
    age = Column(Integer)
    occupation = Column(String(200))
    experience_level = Column(String(200))
    goal = Column(String(200))
    seriousness_level = Column(String(200))
    payment = Column(String(200))


    def save(self, session):
        session.add(self)
        session.commit()

    @classmethod
    def check_register(cls, session, id_):
        obj = session.query(cls).filter(id_ == cls.chat_id).first()
        if not obj:
            return False
        return True






