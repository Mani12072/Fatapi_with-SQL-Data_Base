from sqlmodel import Session, select
from db import engine
from models import Users
from tabulate import tabulate

with Session(engine) as session:
    users = session.exec(select(Users)).all()
    
    # Prepare data for table
    table = [[user.id, user.name, user.email,user.mobile_no,user.gender,user.age] for user in users]
    
    # Print table
    print(tabulate(table, headers=["ID", "Name", "Email","Mobile.No","Gender","Age"], tablefmt="grid"))