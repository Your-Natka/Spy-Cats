from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class SpyCat(Base):
    __tablename__ = "spy_cats"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    years_of_experience = Column(Integer, nullable=False)
    breed = Column(String, nullable=False)
    salary = Column(Integer, nullable=False)

    # один кіт може мати одну місію
    mission = relationship(
        "Mission",
        back_populates="cat",
        uselist=False,
        foreign_keys="[Mission.cat_id]"
    )

class Mission(Base):
    __tablename__ = "missions"
    id = Column(Integer, primary_key=True, index=True)
    cat_id = Column(Integer, ForeignKey("spy_cats.id"), nullable=True)
    completed = Column(Boolean, default=False)

    cat = relationship(
        "SpyCat",
        back_populates="mission",
        foreign_keys=[cat_id]
    )

    targets = relationship("Target", back_populates="mission", cascade="all, delete-orphan")

class Target(Base):
    __tablename__ = "targets"
    id = Column(Integer, primary_key=True, index=True)
    mission_id = Column(Integer, ForeignKey("missions.id"))
    name = Column(String, nullable=False)
    country = Column(String, nullable=False)
    notes = Column(String, default="")
    completed = Column(Boolean, default=False)

    mission = relationship("Mission", back_populates="targets")
