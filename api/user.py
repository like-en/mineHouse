from flask import Blueprint, request, Response, jsonify, json
from werkzeug.security import generate_password_hash, check_password_hash
#引入用户模型
from models import User
from config import db

user_api = Blueprint('user_api', __name__)


@user_api.route('/register', methods=['POST'])
def register():
    name = request.form['name']
    password = request.form['password']
    email = request.form['email']

    password = generate_password_hash(password)

    # 判断用户名是否存在
    result = User.query.filter(User.name == name).all()

    if len(result) == 0:
        user = User(name=name, password=password, email=email)
        db.session.add(user)
        db.session.commit()
        # 将数据转换为字典字符串
        json_str = json.dumps(({'code': 1, 'msg': '注册成功', 'data': user.name}))
        res = Response(json_str)
        # 放置一个登录cookie
        res.set_cookie('name', user.name)
        return res
    else:
        return jsonify({'code': 0, 'msg': '用户已被注册'})


@user_api.route('/login', methods=['POST'])
def login():
    name = request.form['name']
    password = request.form['password']

    user = User.query.filter(User.name == name).first()
    if user:
        if not check_password_hash(user.password, password):
            return jsonify({'code': 0, 'msg': '密码错误'})
        else:
            json_str = json.dumps({'code': 1, 'msg': '登录成功', 'data': user.name})
            res = Response(json_str)
            res.set_cookie('name', user.name)
            return res
    else:
        return jsonify({'code': 0, 'msg': '用户不存在'})


@user_api.route('/logout', methods=['POST'])
def logout():
    name = request.cookies.get('name')
    if name:
        json_str = json.dumps({'code': 1, 'msg': '退出登录'})
        res = Response(json_str)
        res.set_cookie('name', '', expires=0)
        return res
    else:
        return jsonify({'code': 0, 'msg': '未登录'})


@user_api.route('/profile', methods=['POST'])
def profile():
    userName = request.cookies.get('name')
    name = request.form['name']
    password = request.form.get('password', '')
    email = request.form['email']
    addr = request.form.get('addr', '')

    user = User.query.filter(User.name == userName).first()
    if user:
        data = {
            'name': name,
            'email': email,
            'addr': addr
        }
        if password:
            password = generate_password_hash(password)
            data['password'] = password

        # 根据用户id更新用户信息
        db.session.query(User).filter_by(id=user.id).update(data)
        db.session.commit()
        json_str = json.dumps({'code': 1, 'msg': '更新成功', 'data': data})
        res = Response(json_str)
        res.set_cookie('name', name)
        return res
    else:
        json_str = json.dumps({'code':0,'msg':'用户不存在'})
        res = Response(json_str)
        res.set_cookie('name', '', expires=0)
        return res
