from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import String, DateTime, Integer
from datetime import datetime


class Base(DeclarativeBase):
  pass

db = SQLAlchemy(model_class=Base)

class Task(db.Model):
  id: Mapped[int] = mapped_column(primary_key=True)
  title: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
  description: Mapped[str] = mapped_column(String(100))
  due_date: Mapped[datetime] = mapped_column(DateTime)
  completed: Mapped[bool] = mapped_column(default=False)
  priority: Mapped[int] = mapped_column(Integer)
  time: Mapped[datetime] = mapped_column(DateTime)