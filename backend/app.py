'''
PURPOSE: This file holds the flask logic used for actual application. Handles incoming requests from the HTML page,
HOW DATA FLOWS: request from the client --> app.py --> check for validity --> chat.py --> app.py --> MongoDB -->HTML client display
    Data is taken in, and if its valid, app.py calls functions from chat.py to return json file of activity. Then app.py will check that with the mongoDB, if it's a non-repeat activity, 
    then it is saved to mongoDB. If it is a repeat activity, then app.py requests chat.py for a new one. Repeat until valid. Save new activity to MongoDB, and display activity with AJAX to 
    HTML Display.

Other files accesssed: chat.py, db.py, frontend/index.html
'''

import flask
from flask import Flask, render_template, request, jsonify
from chat import test_response
from chat import llama_activity

from db import activities_collection




app = Flask(__name__,
            template_folder = 'frontend/templates',
            static_folder = 'frontend/static')

app.secret_key = 'super-secret-key-for-school'

@app.route("/")
@app.route("/index")
def index():
    app.logger.debug("Main page entry") 
    return render_template('index.html')

#--------------------
#AJAX HANDLERS
#--------------------


# @app.route("/see-saved")
# def display_activities():
#     '''implement mongoDB'''
#     cursor = activities_collection.find()

#     saved_data = {}
#     for doc in cursor:
#         location = doc.get("location")
#         activities = doc.get("activities", [])
#         saved_data[location] = activities

#     return jsonify(saved_data)

@app.route("/api/activities", defaults={'location': None, 'activity': None}, methods=['POST', 'GET'])
@app.route("/api/activities/<location>/<activity>", methods=['DELETE'])
def handle_activity(location, activity):

    #see the saved data
    if request.method == 'GET':
        cursor = activities_collection.find()
        saved_data = {}
        for doc in cursor:
            loc = doc.get("location")
            acts = doc.get("activities", [])
            saved_data[loc] = acts
        return jsonify(saved_data)
    
    #delete an activity
    if request.method == 'DELETE':
        app.logger.debug(f"DEBUG FLASK DELETE request made")
        location = location
        activity = activity

        app.logger.debug(f"DEBUG FLASK /DELETE activity: {activity}, location: {location}")

        result = activities_collection.update_one(
            {'location': location},
            {'$pull': {'activities': activity}}
        )


        # DEBUG: Check if MongoDB actually found the document
        app.logger.debug(f"DEBUG: Matched count: {result.matched_count}")
        app.logger.debug(f"DEBUG: Modified count: {result.modified_count}")
        if result.matched_count == 0:
            return jsonify({"status": "error", "message": "Location not found"}), 404
        

        #fetch new updated document
        updated_doc = activities_collection.find_one({"location": location})
        
        location_removed = False #this block of code is for if the user removes the last activity of a location
        if updated_doc and not updated_doc.get('activities'):
            activities_collection.delete_one({'location': location})
            app.logger.debug(f"DEBUG: Location '{location}' had no activities left, so it was removed.")
            location_removed = True

        app.logger.debug("DEBUG FLASK DELETE: returning jsonify")
        return jsonify({
            "status": "success",
            "location_removed": location_removed,
            "location": location #tell the frontend which location was removed
            })
    

    #POST FOR GET-ACTIVITES
    elif request.method == 'POST':
        app.logger.debug("DEBUG FLASK /api/activities POST request received")
        
        # Read the JSON payload from the frontend
        data = request.get_json() or {}
        userLocation = data.get('location', 'anywhere')
        
        app.logger.debug(f"DEBUG FLASK POST userLocation={userLocation}")
        app.logger.debug("DEBUG FLASK POST Calling LLM...")

        # Call your existing LLM function
        return_activity = llama_activity(userLocation, [])
        app.logger.debug("DEBUG FLASK POST LLM response received!")
        
        # Save to MongoDB matching your original document scheme
        activities_collection.update_one(
            {"location": userLocation},
            {"$push": {"activities": return_activity}},
            upsert=True
        )

        # Return JSON back to the frontend
        return jsonify({
            "status": "success",
            "location": userLocation,
            "activity": return_activity
        }), 201


#--------------------
#END AJAX HANDLERSme if this is working
#--------------------


@app.errorhandler(404)
def page_not_found(error):
    app.logger.debug(f"Page not found: {error}")
    flask.session['linkback'] = flask.url_for("index")
    return render_template('404.html'), 404

@app.route("/test-ollama")
def test_ollama():
    response = test_response()

    message_content = response['message']['content']
    return message_content
if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)