from flask import Flask, Blueprint, render_template,redirect
from config import db
from models import User,House;

user_page = Blueprint('user_page', __name__,url_prefix='/user')

@user_page.route('/')
def index(name):
    user = User.query.filter_by(User.name == name).first()
    if user:
        return render_template('user.html',user=user)
    else: # 没找到就返回首页
        return redirect('/')