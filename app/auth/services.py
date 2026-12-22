from ..security import Password
from ..database import db, User
from flask_sqlalchemy import SQLAlchemy
from ..exceptions import YourDataIsDuplicated, YourPassswordIsNotCorrect, YourEmailIsNotCorrect

class AuthService(Password):
    def __init__(self, username:str, password:str, email:str):
        self.db:SQLAlchemy = db
        self.email:str = email
        self.username:str = username
        self.password:str = password

    def _email_duplicate(self) -> bool:return self.db.session.query(User).filter_by(email=self.email).first() is not None
    def _username_duplicate(self) -> bool:return self.db.session.query(User).filter_by(username=self.username).first() is not None
    def _create_user(self) -> User:return User(email=self.email, password=self.hash_password(self.password), username=self.username)

    def register(self) -> User:
        if self._email_duplicate() or self._username_duplicate():
            raise YourDataIsDuplicated("your username or password is duplicated")
        user:User = self._create_user()
        self.db.session.add(user)
        self.db.session.commit()
        return user

    def _found_user(self) -> User:return self.db.session.query(User).filter_by(email=self.email, username=self.username).first()
    def _check_password(self, user) -> bool:return self.verify_password(self.password, user.password)
    def login(self) -> User:
        user:User = self._found_user()
        if not user:raise YourEmailIsNotCorrect("your email is not verified")
        elif not self._check_password(user):raise YourPassswordIsNotCorrect("your password is not correct")
        else:return user

Service = AuthService