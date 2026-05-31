'''
PURPOSE: Save and relay previous activities tracked throughout the lifespan of the application. 
    Must have written functions: check_data, serve_data, save_data
'''

from pymongo import MongoClient

MONGO_URI = "mongodb://admin:supersecretpassword@mongodb:27017/?authsource=admin"

client = MongoClient(MONGO_URI)

#create/connect to database for something_to_do_inator
db = client['something_to_do_inator']

#create/connect to a collection named 'activities'
activities_collection = db['activities']