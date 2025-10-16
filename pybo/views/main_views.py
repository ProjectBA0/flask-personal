from flask import Blueprint, redirect, url_for


bp = Blueprint('main', __name__, url_prefix='/')

@bp.route('/hello')
def hello_world():
    return 'Hello Pybo!'

@bp.route('/')
def index():
    return redirect(url_for('question._list'))

#HTTP 주요 응답오류코드 종류
#오류코드 200 성공 OK
#오류코드 404 서버가 요청한 페이지없음(Not Found)
#오류코드 500 서버오류 (Internal Server Error)


