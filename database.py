# define path
SQLALCHEMY_DATABASE_URL = 'sqlite:///./todosapp.db'#'postgresql+psycopg2://postgres:test1234@localhost/TodoApplicationDatabase'

# data base engine - open connection or use db
from sqlalchemy import create_engine

engine = create_engine(SQLALCHEMY_DATABASE_URL)

# create session local class 
from sqlalchemy.orm import sessionmaker

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# create database object that we use later on
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()