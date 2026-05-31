'''
DEPRICATEDXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
PURPOSE: Make use of Overpass api to get POI's within a given radius of User.
Recieve querry from chat.py -> processed
Return json of potential places. Then those get sent to LLM in chat.py to turn back into natural language
other files accessed: app.py
'''
import requests
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def get_points(loc: tuple, activity: str) -> dict: #dict is json
    '''
    Query points of interest from Overpass API
    loc is a tuple with radius, lat, lon
    activity: 'key=value' is passed from the LLM's turning the natural language of the query into 
    a searchable item in Overpass API'''


    key, value = activity.split('=')

    overpass_url = "http://overpass-api.de/api/interpreter"
    headers = {'User-Agent': 'something-to-do-inator/mvp (Contact: uomvpproject@gmail.com)'}
    #required for Overpass API security reasons. Made a new email for this

    #NOTE: input must be sanatized to prevent bad requests
    overpass_query = f"""
    [out:json][timeout:25];
    (
      nwr["{key}"="{value}"](around:{loc[0]},{loc[1]},{loc[2]});
    );
    out body 10;
    """

    try:
        response = requests.post(overpass_url, data=overpass_query, headers=headers) #actual pass to api
        response.raise_for_status()

        data = response.json()
        return data.get('elements', [])
    
    except requests.exceptions.RequestException as e:
        logger.error(f"Error connecting to Overpass API with activity '{activity}': {e}")
        return None