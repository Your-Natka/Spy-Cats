from pydantic import BaseModel
from typing import List, Optional

# ---------------- SpyCat ----------------
class SpyCatBase(BaseModel):
    name: str
    years_of_experience: int
    breed: str
    salary: int

class SpyCatCreate(SpyCatBase):
    pass

class SpyCatUpdate(BaseModel):
    salary: int

class SpyCatOut(SpyCatBase):
    id: int
    mission_id: Optional[int]

    class Config:
        from_attributes = True

# ---------------- Target ----------------
class TargetBase(BaseModel):
    name: str
    country: str
    notes: Optional[str] = ""
    completed: Optional[bool] = False

class TargetCreate(TargetBase):
    pass

class TargetOut(TargetBase):
    id: int

    class Config:
        from_attributes = True

# ---------------- Mission ----------------
class MissionBase(BaseModel):
    cat_id: Optional[int] = None

class MissionCreate(MissionBase):
    targets: List[TargetCreate]  # при створенні місії передаються цілі

class MissionOut(MissionBase):
    id: int
    completed: bool
    targets: List[TargetOut]

    class Config:
        from_attributes = True