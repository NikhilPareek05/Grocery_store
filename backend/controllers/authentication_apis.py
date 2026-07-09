from flask_restful import Resource
from flask import request, jsonify, make_response

from controllers.user_datastore import user_datastore
from flask_security import utils, auth_token_required , roles_required
from controllers.database import db


class CheckEmailAPI(Resource):
    def post(self):
        credentials = request.get_json()

        if not credentials:
            result = {
                'message': 'No credentials provided'
            }

            return make_response(jsonify(result),400)
        email = credentials.get('email',None)

        if not email: 
            result = {
                'message': 'Email is required'
            }

            return make_response(jsonify(result),400)

        user =  user_datastore.find_user(email = email)
        if user:
            return make_response(jsonify({'available':False}),200)
        else:
            return make_response(jsonify({'available':True}),200)



        

class LoginAPI(Resource):
    def post(self):
        login_credentials = request.get_json()

        if not login_credentials:
            result = {
                'message' : 'Login credentials'
            }

            return make_response(jsonify(result),400)

        if not login_credentials.get('email') or not login_credentials.get('password'):
            return make_response(jsonify({'message': 'Email and password are required'}), 400)

        user = user_datastore.find_user(email=login_credentials.get('email'))

        if not user:
            result = {
                'message': 'User not found'
            }
            return make_response(jsonify(result), 404)
        
        if not utils.verify_password(login_credentials.get('password'), user.password):
            result = {
                'message': 'Inavlid password'
            }
            return make_response(jsonify(result),401)
        

        auth_token = user.get_auth_token()

        utils.login_user(user)

        response = {
            'message': 'Login successful',
            'user_details':{
                'id': user.id,
                'email': user.email,
                'roles' : [role.name for role in user.roles],
                'auth_token': auth_token
            }
        }
        
        return make_response(jsonify(response),200)
    
class LogoutAPI(Resource):
    @auth_token_required
    # @role_required('admin')
    def post(self):
        utils.logout_user()

        response = {
            'message':'Logout successful'
        }

        return make_response(jsonify(response),200)

class RegisterAPI(Resource):
    def post(self):
        creds = request.get_json()
        if not creds:
            response = {
                'message': 'Missing Credentials'
            }

            return make_response(jsonify(response),400)
        
        if not creds.get('email') or not creds.get('password'):
            response = {
                'message': 'Email and passsword are required'
            }

            return make_response(jsonify(response),400)

        if user_datastore.find_user(email = creds.get('email')):
            response = {
                'message': 'User already exists'
            }

            return make_response(jsonify(response),400)
        user_role = user_datastore.find_role('user')


        user_datastore.create_user(
            email = creds.get('email'),
            password = creds.get('password')

        )
        db.session.commit()
        response = {
            'message': 'User registration successful',
            'user_details':{
                'email': creds.get('email'),
                'roles':[user_role.name]
            }
        }

        return make_response(jsonify(response),201)

        

    # def get(self):
    #     pass

    # def put(self):
    #     pass
    