from fastapi import FastAPI, HTTPException, status,Depends
from database import Base,engine,get_db
from models import Teams
import service
from schema import TeamRequest
from sqlalchemy.orm import Session
Base.metadata.create_all(bind=engine)
app=FastAPI()

@app.get("/health")
def health():
    return{"status":"api is running"}

@app.get("/Teams")
def get_all_list(db:Session =Depends(get_db)):
    list_team= service.get_all_team(db)
    if not list_team:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="danh sach trong"
        )
    return list_team

@app.get("/Teams/{team_id}")
def get_team_by_id(team_id:int,db:Session =Depends(get_db)):
    team = service.get_all_team(team_id,db)
    if not team:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="khong tim thay"
        )
    
@app.post("/Teams")
def add_team(new_team:TeamRequest, db:Session =Depends(get_db)):
    return service.post_team(new_team,db)

@app.put("/Teams/{team_id}")
def put_team_id (team_id:int,update_data:TeamRequest, db:Session =Depends(get_db)):
    team= service.update_team(team_id,update_data,db)
    if not team:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="danh sach trong"
        )
    return team

@app.delete("/Teams/{team_id}")
def delete_team_id(team_id:int,db:Session =Depends(get_db)):
    deleted= service.delete_team(team_id,db)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="danh sach trong"
        )
    return{"message":"da xoa"}


