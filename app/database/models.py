from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String
from flask_login import UserMixin
from .db import db


class User(db.Model, UserMixin):
    __tablename__ = 'users'
    def __init__(self, email: str, password: str, username: str):
        self.email = email
        self.password = password
        self.username = username

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True
    )

    email: Mapped[str] = mapped_column(
        String(254),
        unique=True,
        nullable=False
    )

    password: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    username: Mapped[str] = mapped_column(
        String(30),
        unique=True,
        nullable=False
    )