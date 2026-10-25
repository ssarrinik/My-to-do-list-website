from typing import List
from flask_login import UserMixin
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy import String, DateTime, Integer, ForeignKey
from datetime import datetime

class Base(DeclarativeBase):
  pass

db = SQLAlchemy(model_class=Base)

class Task(db.Model):
  __tablename__ = "task_table"

  id: Mapped[int] = mapped_column(primary_key=True)
  title: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
  description: Mapped[str] = mapped_column(String(100))
  due_date: Mapped[datetime] = mapped_column(DateTime)
  completed: Mapped[bool] = mapped_column(default=False)
  priority: Mapped[int] = mapped_column(Integer)
  time: Mapped[datetime] = mapped_column(DateTime)
  user_id: Mapped[int | None] = mapped_column(ForeignKey("user_table.id"))
  user: Mapped["User | None"] = relationship(back_populates="tasks")

class User(UserMixin, db.Model):
  __tablename__ = "user_table"
  id: Mapped[int] = mapped_column(primary_key=True)
  username: Mapped[str] = mapped_column(String(100))
  email: Mapped[str] = mapped_column(String(100))
  password: Mapped[str] = mapped_column(String(250))
  tasks: Mapped[List[Task]] = relationship(back_populates="user")
