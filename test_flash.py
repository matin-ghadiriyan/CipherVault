import sys
sys.path.insert(0, '.')
from app import App
from config import Config
from app.database import db

app = App(Config).main()
app.config.update(TESTING=True, SQLALCHEMY_DATABASE_URI='sqlite:///:memory:', SECRET_KEY='test')

with app.app_context():
    db.create_all()

with app.test_client() as c:
    r = c.post('/register', data={'email': 'a@b.com', 'username': 'ab', 'password': '123456789012', 'confirm_password': '123456789012'}, follow_redirects=True)
    print('status', r.status_code)
    print('success flash:', 'ثبت نام شما انجام شد'.encode() in r.data)

    r2 = c.post('/register', data={'email': 'a@b.com', 'username': 'ab', 'password': '123456789012', 'confirm_password': '123456789012'}, follow_redirects=True)
    print('dup status', r2.status_code)
    print('dup flash:', 'قبلاً ثبت شده'.encode() in r2.data)

    r3 = c.post('/register', data={'email': 'bad', 'username': 'ab2', 'password': '123456789012', 'confirm_password': '123456789012'}, follow_redirects=True)
    print('bad status', r3.status_code)
    print('form error flash:', 'فیلدهای فرم را بررسی'.encode() in r3.data)