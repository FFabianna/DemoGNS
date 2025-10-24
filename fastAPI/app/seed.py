# seed.py
from app.database import SessionLocal, engine
from app.models import Base, Item  # Ajusta Item y Base a tu modelo real
from faker import Faker

fake = Faker()

def seed_data():
    # Crear tablas si no existen
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    # Crear 10 registros de ejemplo
    for _ in range(10):
        item = Item(
            name=fake.word(),
            description=fake.sentence()
        )
        db.add(item)
    
    db.commit()
    db.close()
    print("✅ Datos iniciales creados.")

if __name__ == "__main__":
    seed_data()
