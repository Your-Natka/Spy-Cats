from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List

from database import get_db
from models import Mission, SpyCat, Target
from schemas import MissionCreate, MissionOut, TargetBase, TargetCreate, TargetOut

router = APIRouter(prefix="/missions", tags=["Missions"])

# ---------------- Create Mission with Targets ----------------
@router.post("/", response_model=MissionOut)
def create_mission(mission: MissionCreate, db: Session = Depends(get_db)):
    if len(mission.targets) < 1 or len(mission.targets) > 3:
        raise HTTPException(status_code=400, detail="Mission must have 1-3 targets")
    
    db_mission = Mission(cat_id=mission.cat_id, completed=False)
    db.add(db_mission)
    db.commit()
    db.refresh(db_mission)
    
    for t in mission.targets:
        db_target = Target(
            name=t.name,
            country=t.country,
            notes=t.notes,
            completed=t.completed,
            mission_id=db_mission.id
        )
        db.add(db_target)
    db.commit()
    db.refresh(db_mission)
    
    return db_mission

# ---------------- List Missions ----------------
@router.get("/", response_model=List[MissionOut])
def list_missions(db: Session = Depends(get_db)):
    missions = db.query(Mission).all()
    return missions

# ---------------- Get Single Mission ----------------
@router.get("/{mission_id}", response_model=MissionOut)
def get_mission(mission_id: int, db: Session = Depends(get_db)):
    mission = db.query(Mission).filter(Mission.id == mission_id).first()
    if not mission:
        raise HTTPException(status_code=404, detail="Mission not found")
    return mission

# ---------------- Assign Cat to Mission ----------------
@router.patch("/{mission_id}/assign/{cat_id}", response_model=MissionOut)
def assign_cat(mission_id: int, cat_id: int, db: Session = Depends(get_db)):
    mission = db.query(Mission).filter(Mission.id == mission_id).first()
    if not mission:
        raise HTTPException(status_code=404, detail="Mission not found")
    cat = db.query(SpyCat).filter(SpyCat.id == cat_id).first()
    if not cat:
        raise HTTPException(status_code=404, detail="Cat not found")
    if cat.mission_id:
        raise HTTPException(status_code=400, detail="Cat already has a mission")
    mission.cat_id = cat.id
    cat.mission_id = mission.id
    db.commit()
    db.refresh(mission)
    return mission

# ---------------- Update Target Notes / Complete ----------------
@router.patch("/{mission_id}/targets/{target_id}", response_model=TargetOut)
def update_target(
    mission_id: int,
    target_id: int,
    target_update: TargetBase,
    db: Session = Depends(get_db)
):
    target = db.query(Target).filter(Target.id == target_id, Target.mission_id == mission_id).first()
    if not target:
        raise HTTPException(status_code=404, detail="Target not found")
    
    mission = db.query(Mission).filter(Mission.id == mission_id).first()
    if mission.completed or target.completed:
        raise HTTPException(status_code=400, detail="Cannot update notes or completed target")
    
    target.notes = target_update.notes
    target.completed = target_update.completed
    db.commit()
    db.refresh(target)
    
    # Перевірка, чи всі цілі завершені -> тоді місія завершена
    all_targets = db.query(Target).filter(Target.mission_id == mission_id).all()
    if all(t.completed for t in all_targets):
        mission.completed = True
        db.commit()
        db.refresh(mission)
    
    return target

# ---------------- Delete Mission ----------------
@router.delete("/{mission_id}")
def delete_mission(mission_id: int, db: Session = Depends(get_db)):
    mission = db.query(Mission).filter(Mission.id == mission_id).first()
    if not mission:
        raise HTTPException(status_code=404, detail="Mission not found")
    if mission.cat_id:
        raise HTTPException(status_code=400, detail="Cannot delete assigned mission")
    db.delete(mission)
    db.commit()
    return {"detail": "Mission deleted successfully"}
