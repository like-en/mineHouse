from flask import Flask, Blueprint, render_template

list_page = Blueprint('list_page', __name__,url_prefix='/list')

@list_page.route('/pattern/<int:page>')
def index(page):
    return render_template('list.html')
