'''
PURPOSE: access Ollama running llama 3.2:latest, use constant prompt to return a single activity. Not that complicated
        Note: This file indirectly accesses db.py through app.py, not direct to maintain clear seperation of concerns.

Other files accessed: app.py. Thats it, there should be no need for anything else. 
'''
import os
import requests

import ollama
from db import activities_collection

client = ollama.Client(host='http://ollama:11434/') #the port ollama runs on locally

def test_response():
        #testing response
        response = client.chat(model='llama3:latest', messages=[{'role': 'user', 'content': 'Ping me if this is working'} ])
        return response

def llama_activity(loc, prev_activities = []):
        '''
        takes in loc, prev_activities
        loc: (a string of the locational area): locational data that will be uesd to suggest realistic
        activities; like it wont sugget "visit the beach" to somebody in Colorado.

        prev_activities=[]: will be a list from mongodb of previous activities, gets rid of repeats. set to none initially for testing purposes
                or in case the db is down for some reason

        returns: a string of activity, just pure and simple: swimming, visit the beach, rock climbing, go out to eat, go work out, anything
        '''
        db_record = activities_collection.find_one({'location': loc})

        if db_record and "activities" in db_record:
                exclusion_list = db_record['activities']

        elif prev_activities:
                #in case for some reason prev_activities is passed in manually
                exclusion_list=prev_activities
        else:
                exclusion_list = []

        prompt_content = f"Location: {loc}\nprev_activities: {exclusion_list}"
        # response = client.chat(modle='my-activity-model', messages=[{'role:' 'user', 'content': f'location: {loc}'} ])
        response = client.chat(model='my-activity-model', messages=[{'role': 'user', 'content': prompt_content} ])
        return response['message']['content']