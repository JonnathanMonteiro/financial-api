import os

class Config:

   SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key'
   SQLALCHEMY_DATABASE_URI = 'sqlite:///finance.db'
   SQLALCHEMY_TRACK_MODIFICATIONS = False
   JWT_SECRET_KEY = os.environ.get('JWT_SECRET') or 'jwt-secret'

