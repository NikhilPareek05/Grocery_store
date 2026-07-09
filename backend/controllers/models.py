from controllers.database import db
from flask_security import UserMixin, RoleMixin


class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key = True)
    email = db.Column(db.String(220), unique = True, nullable = False)
    password = db.Column(db.String(244),nullable = False)
    active =  db.Column(db.Boolean(),default = True)
    fs_uniquifier = db.Column(db.String(250),unique = True,nullable = False)
    fs_token_uniquifier = db.Column(db.String(255),unique = True,nullable = False)



    roles = db.relationship('Role', secondary = 'user_roles')

class Role(db.Model,RoleMixin):
    id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String(80), unique = True, nullable = False)

    description = db.Column(db.String(255))

class UserRoles(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    role_id = db.Column(db.Integer, db.ForeignKey('role.id'))

class Product(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String(80), nullable = False)
    description = db.Column(db.String(255))
    price = db.Column(db.Float, nullable = False)
    quantity = db.Column(db.Integer, nullable = False)

    def __repr__(self):
        return f'<Product {self.name}>'

class Categories(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String(80), nullable = False)
    description = db.Column(db.String(255))

    def __repr__(self):
        return f'<Category {self.name}>'