from fastapi import APIRouter,Depends,HTTPException
from sqlmodel import Session,select
from models import Users
from schema.users import UserCreate,UserUpdate
from db import get_session


router=APIRouter(prefix="/user",tags=["Users"])

@router.post("/")
def create(user: UserCreate, session: Session = Depends(get_session)):
    new_user = Users(
        name=user.name,
        email=user.email,
        mobile_no=user.mobile_no,
        age=user.age,
        gender=user.gender
    
    )
    session.add(new_user)
    session.commit()
    session.refresh(new_user)
    return {
        "message": "New user was successfully created",
        "data": new_user
    }


@router.get("/")
def get_all_users(session: Session = Depends(get_session)):
    users = session.exec(select(Users)).all()
    return {
        "message": "All users retrieved successfully",
        "data": users
    }



@router.get("/{user_id}")
def get_byid(user_id:str,session: Session=Depends(get_session)):
    user=session.get(Users,user_id)
    if not user:
        raise HTTPException(status_code=404,detail="User not Found")
    return user

@router.patch("/{user_id}")
def update_user(user_id: str, update_data: UserUpdate, session: Session = Depends(get_session)):
    user = session.get(Users, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not Found")

    update_dict = update_data.model_dump(exclude_unset=True)  # only fields sent
    for k, v in update_dict.items():
        setattr(user, k, v)

    session.commit()
    session.refresh(user)

    return {"message": "User updated successfully", "data": user}


@router.delete("/{user_id}")
def delete_user(user_id:str,session: Session=Depends(get_session)):
    user=session.get(Users,user_id)
    if not user:
        raise HTTPException(status_code=404,detail="user data was not found")
    session.delete(user)
    session.commit()
    return "User was deleted was successfully"





