import os
from dotenv import load_dotenv
from app import app
from models import *
load_dotenv()

# ans = os.getenv('DB_PASS')
# print(ans)

with app.app_context():
    datas = User.query.all()
    for data in datas:
        print(data.id,data.name)
