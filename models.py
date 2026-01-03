# db/models.py
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String, Float, Text, Date, ForeignKey
from sqlalchemy.orm import relationship
from db.database import engine

Base = declarative_base()

class Student(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200))
    email = Column(String(200), unique=True, index=True)
    password = Column(String(255))
    state = Column(String(100))
    category = Column(String(50))
    income = Column(Integer)
    cgpa = Column(Float)
    interests = Column(Text)

    applications = relationship("Application", back_populates="student")

class Scholarship(Base):
    __tablename__ = "scholarships"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(300))
    provider = Column(String(200))
    description = Column(Text)
    state = Column(String(100))
    category = Column(String(100))
    min_cgpa = Column(Float)
    income_limit = Column(Integer)
    deadline = Column(Date)
    apply_link = Column(String(500))

    applications = relationship("Application", back_populates="scholarship")

class Application(Base):
    __tablename__ = "applications"
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    scholarship_id = Column(Integer, ForeignKey("scholarships.id"))
    status = Column(String(50), default="Submitted")

    student = relationship("Student", back_populates="applications")
    scholarship = relationship("Scholarship", back_populates="applications")

# Create tables
def init_db():
    Base.metadata.create_all(bind=engine)

if __name__ == "__main__":
    init_db()
    print("DB tables created")
