from pydantic import BaseModel
class TeamRequest(BaseModel):
    country_name:str
    coach_name:str
    group_name:str
    points:int
