from flask import Flask, Blueprint, render_template
from config import db
from models import House;

index_page = Blueprint('index_page',__name__)

@index_page.route('/')
def index():
    house_total = House.query.count()
    house_new_list = House.query.order_by(House.publish_time.desc()).limit(10).all()
    house_hot_list = House.query.order_by(House.page_views.desc()).limit(10).all()

    return render_template('index.html',total=house_total,new_list=house_new_list,hot_list=house_hot_list)
