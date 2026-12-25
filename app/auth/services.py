from ..exceptions import YourDataIsDuplicated, YourPasswordIsNotCorrect, YourEmailIsNotCorrect, YourDataIsNone
from flask_sqlalchemy import SQLAlchemy
from flask_login import login_user
from ..security import Password
from ..database import db, User
from typing import Any

class AuthService(Password):
    def __init__(self, username:str | None=None, password:str | None=None, email:str | None=None):
        super().__init__()
        self.db:SQLAlchemy = db
        if not password or not email:raise YourDataIsNone("your username or password is None")
        self.email:str | None = email
        self.username:str | None = username
        self.password:str | None = password

    def _check_none_data(self, **values:Any) -> Any:
        for value in values.values():
            if not value:raise YourDataIsNone("your username or password is None")
        return values

    def _email_duplicate(self) -> bool:return self.db.session.query(User).filter_by(email=self.email).first() is not None
    def _username_duplicate(self) -> bool:return self.db.session.query(User).filter_by(username=self.username).first() is not None
    def _create_user(self) -> User | None:return User(
                **self._check_none_data(
                    username=self.username,
                    email=self.email,
                    password=self\
                        .hash_password(
                            self\
                                ._check_none_data(
                                    password=self.password).get("password")
                    )
                )
            ) if self.username else None

    def register(self) -> User:
        if self._email_duplicate() or self._username_duplicate():
            raise YourDataIsDuplicated("your username or password is duplicated")
        user:User | None = self._create_user()
        if not user:raise YourDataIsNone("your username is None")
        self.db.session.add(user)
        self.db.session.commit()
        login_user(user)
        return user

    def _found_user(self) -> User | None:
        q:User | None = self.db.session.query(User).filter_by(email=self.email).first()
        if not q:raise YourEmailIsNotCorrect("your email is not correct")
        #check hasing password
        if not self.verify_password(self.password, q.password):raise YourPasswordIsNotCorrect("your password is not correct")
        return q
    def login(self) -> User:
        user:User | None = self._found_user()
        if not user:raise YourEmailIsNotCorrect("your email is not verified")
        else:
            login_user(user)
            return user
Service = AuthService
