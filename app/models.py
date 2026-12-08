import re
from datetime import datetime

from werkzeug.security import check_password_hash , generate_password_hash
from sqalchemy import MetaData, Table , inspect
from flask_sqlalchemy import SQLAlchemy


db = SQLAlchemy()

class User(db.Model):
    __tablename__ = "users"
    __bind_key__ = "auth"

    id = db.Column(db.Integer , primary_key=True )
    username = db.Column(db.String(80) , unique = True , nullable = False)
    password_hash = db.Column(db.String(255) , nullable = False )

    def set_password(self,raw_password:str ) -> None:
        self.password_hash = generate_password_hash(raw_password)

    def check_password(self,raw_password:str ) -> bool:
        return check_password_hash(self.password_hash , raw_password )

