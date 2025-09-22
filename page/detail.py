from flask import Flask, Blueprint, render_template,redirect,request, jsonify,Response,json
from models import House, User;
from config import db

detail_page = Blueprint('detail_page', __name__,url_prefix='/house')
@detail_page.route('/<int:hid>')
def index(hid):
    # 从数据库中查找房源id为hid的房源对象
    house = House.query.get(hid)
    if house:

        facilities = house.facilities
        facilities = facilities.split('-')

        recommend_list = House.query.filter(House.address == house.address).order_by(House.page_views.desc()).limit(6).all()
        house.increment_view_count()
        # 获取用户信息
        Name = request.cookies.get('name')
        user = User.query.filter(User.name == Name).first()
        # 默认收藏状态为False
        collection_status = False
        if user:
            collect_id = user.collect_id
            #判断当前用户是否有收藏
            collect = collect_id.split(',') if collect_id else []
            # 判断是否有收藏
            collection_status = True if str(hid) in collect else False;
        else:
            collection_status = False;
            # 默认渲染首页模板
            return render_template('detail.html', house=house, facilities=facilities_list, recommend=recommend_list,
                                   collection=collection_status)
    else:
        # 如果没有查找到对应的房源对象，则重定向到首页
        return redirect('/')
def deal_none(word):
    if len(word) == 0 or word is None:
        return '无消息'
    else:
        return word

detail_page.add_app_template_filter(deal_none,'dealNone')
