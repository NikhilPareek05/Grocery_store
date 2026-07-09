from flask_restful import Resource
from flask import request, jsonify, make_response
from flask_security import utils, auth_token_required , roles_required

from controllers.database import db
from controllers.user_datastore import user_datastore
from controllers.models import *


# CRUD APIs for Categories 

class CategoryCrudAPI(Resource):
    def get(self, category_id = None):
        if category_id:
            category = Categories.query.get(category_id)
            if not category:
                return make_response(jsonify({'message':'Category not found'}),400)
            
            response = {
                'id': category.id,
                'name': category.name,
                'description': category.description
            }

            return make_response(jsonify(response),200)
        else:
            categories = Categories.query.all()
            response = []
            for category in categories:
                response.append({
                    'id': category.id,
                    'name': category.name,
                    'description': category.description
                })
            return make_response(jsonify(response),200)
        
    @auth_token_required
    @roles_required('admin')
    def post(self):
        data = request.get_json()

        if not data:
            response = {
                'message': 'No data provided'
            }
            return make_response(jsonify(response),400)
        
        name = data.get('name')
        description = data.get('description')

        if not name:
            response = {
                'message':'Category name is required'
            }

            return make_response(jsonify(response),400)
        
        new_category  = Categories(name = name, description = description)

        db.session.add(new_category)
        db.session.commit()

        response = {
            'message': 'Category created succesasfully',
            'Category_details':{
                'id': new_category.id,
                'name': new_category.name,
                'description': new_category.description
            }
        }

        return make_response(jsonify(response),201)
    

    @auth_token_required
    @roles_required('admin')

    def put(self, category_id):
        category = Categories.query.get(category_id)

        if not category:
            response = {
                'message':'Category not found'
            }

            return make_response(jsonify(response),400)
        
        data = request.get_json()

        if not data:
            response = {
                'message':'No data provided'
            }

            return make_response(jsonify(response),400)
        
        name = data.get('name')
        description = data.get('description')

        if name:
            if Categories.query.filter_by(name = name).first():
                response = {
                    'message':'Category with this name already exists'
                }
                return make_response(jsonify(response),400)
            category.name = name

        if description:
            category.description  = description

        db.session.commit()

        response = {
            'message':'Category updated successfully',
            'Category_details':{
                'id': category.id,
                'name': category.name,
                'description': category.description
            }
        }

        return make_response(jsonify(response),200)
    
    @auth_token_required
    @roles_required('admin')

    def delete(self, category_id):
        category = Categories.query.get(category_id)

        if not category:
            response = {
                'message':'category not found'
            }

            return make_response(jsonify(response),400)
        
        db.session.delete(category)
        db.session.commit()

        response = {
            'message':'Category deleted successfully'
        }

        return make_response(jsonify(response),200)
    




    

        