from flask import Flask
from config import Config,db
from page.user import user_page
from page.index import index_page
from api.user import user_api

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)

app.register_blueprint(user_page,url_prefix='/user')
app.register_blueprint(index_page,url_prefix='/')
app.register_blueprint(user_api)

if __name__ == '__main__':
    app.run()
