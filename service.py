from sqlalchemy.orm import Session
from models import Teams
from schema import TeamRequest

def get_all_team(db:Session):
    return db.query(Teams).all()

def post_team(new_team: TeamRequest, db:Session):
    team=Teams(
        country_name=new_team.country_name,
        coach_name=new_team.coach_name,
        group_name=new_team.group_name,
        points=new_team.points,
    )
    db.add(team)
    db.commit()
    db.refresh(team)
    return team

def update_team(team_id:int,update_data:TeamRequest, db:Session):
    find_team= db.query(Teams).filter(Teams.id== team_id).first()
    if find_team:
        find_team.country_name=update_data.country_name
        find_team.coach_name=update_data.coach_name
        find_team.group_name=update_data.group_name
        find_team.points=update_data.points

        return find_team

def delete_team(team_id:int,db:Session):
    find_team=db.query(Teams).filter(Teams.id== team_id).first()
    if find_team:
        db.delete(find_team)
        db.commit()
        return True
    return False