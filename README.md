## DO SOMETHING-INATOR
works as a sort of travel agent. Input a location, llm outputs something to do there.

**Bitbucket Repo:** [https://bitbucket.org/sawyerncis322/mvp-do-something-inator/src]
**Video Demo:** [https://canvas.uoregon.edu/files/folder/users_190801/CS322]

# In this REPO
-Backend - contains backend - flask, Ollama LLM, and a Dockerfile
-Frontend - contains HTML, JavaScript, CSS files

-Modelfile - this file is the prompt used by Ollama Llama3 LLM to generate activities
-something-to-do-inator - a document of my personal journey throughout this project. This file is in no way professional or helpful, if anything it most closely resembles the scrawlings of a man gone insane. It was used as a way to try to keep track of where I was in the project, my thought process, and my frustrations: a journal. Read it if you feel like laughing at incompetence. 
README.md


# Tech Stack
docker - used for portability

flask 
    - used for managing the backend server
    -The flask server runs on ports 5000:5000 , this is the main port for the project.
    

mongo: mongo:latest 
    - database to store activities/locations
    -The mongodb runs on ports 27017:27017

ollama: Llama3:latest 
    - the LLM with a custom prompt. This is used to generate the activities based on locations
    -The LLama3 model runes on ports 11434:11434

javascript: jquery-3.7.1.min.js 
    - used for front end ajax.

# Instructions

#change directory into the parent directory (MVP-doSomething)  

```cd MVP-doSomething```

#now bring up docker   

```docker compose up --build```

#now you must load up the ollama model with custom prompt
#this command takes you inside the OllamaMVP docker container, and loads up a custom model   

```docker exec -it OllamaMVP ollama create my-activity-model -f /root/Modelfile```

visit localhost:5000 to get started

# RESTful API - /api/activities
Create (POST /api/activities): This operation is responsible for generating new data and establishing a new record in your system.
    Happens when the user generates new activities
    It also stores (Updates) the new generated value 
Read (GET /api/activities): This operation retrieves existing data from your database without making any modifications to the data structure or state.
    Happens when the uesr displays stored activities
Delete (DELETE /api/activities/<location>/<activity>): This operation targets a highly specific, existing sub-resource and permanently wipes it out.
    Happens when the user presses the "X" to delete an activity from a location.

# Testing
There are no pytests, however there is extensive use of debug statements in the Flask application and the JavaScript should anything go awry after modification. There were tests for the connection to opAPI.py, but since that file is depricated - and just left in for proof of concept - I have removed them entirely.


# What is cool about your project? (Be concrete: what makes it unique or interesting?)
The thing that makes this project interesting is that it hosts everything locally on the machine. Originally I wanted to call to an external LLM, something like chatGPT, Gemini, etc. However, I am a broke college student who is not willing to spend money, so  I decided to host a small LLM locally through Docker. This worked very well, the only drawback is that it takes a lot of storage and memory that might not be needed otherwise with an API access.

# What AI tool(s) did you use, and for what specific tasks (e.g., prompt generation, code completion, text generation, model inference)? Include exact prompts or model endpoints you used (if not secret).
I used A.I. throught every step making this project. Before I even started programming I made sure to try to map out the project, and asking it to help me research certain tools such as A.I. API's - even though I decided against it in the end - that I could use. It was very helpful in highlighting conflicts in my development plan before I got too far into them. 
I also used A.I. heavily for writing the front end, specifically HTML and CSS, and a little bit of the JavaScript. I absolutely do not like writing these languages, specifically HTML due to how its tags work, I think it is overdone. I am also a beginner in them so perhaps thats why.
A.I. is also used by the project itself. You can see the exact prompt that the Llama3 model uses in Modelfile. This can also be tweaked if the user is in need of more specific responses, I.E. user specifically wants restaraunts.

# What did you learn by applying the code / building the project?
I learned many different things building this project, but the one I'm most interested in was A.I. integration - this is something that has not been explored in class. I've used A.I. as a pair programmer before, but this was my first time ever integrating it into my project and having it act "autonomosly". I am definetly going to tinker with this in future personal projects.
In A.I. I also researched a fair amount about RAG - Retrieval Augmented Generation. If I had more time with this project, this is what I would have implemented. In laymans terms, RAG is a more optimal way for an A.I. to generate tags or keys to search an existing API with. In this project, I would have implemented it by having an LLM generate tags to use in something like Googles Places API, where it generates a few tags related to the location, then grabs those tags from the API, which is more reliable and reduces the chances of hallucinations. Note that I am in no way at a point where I fully understand RAG since I didn't even implement it, but it was something I found interesting nontheless and something I plan to explore at a later date.

# What were the main technical challenges? How did you solve them?
The main technical challenges can all be seen in detail in the something-to-do-inator file, this is just the highlights. The first hurdle was finding out how I was going to get the activities based on location. Originally I wanted to connect to an API like Google Places, but that costs money, and I wasn't willing to pay. Then I found an open source version called Overpass API. I actually wrote the entire program in backend/opAPI.py to connect to it, and it worked, but not well. The problem with opAPI is that the way it's locations are stored are volunteer input key:values, thus there is no rigid guidelines for what to access. Sometimes restaraunts are labeled food:pizza place, other time sthey are labeled as amenities. While there are some community standards, they are not always followed, and thus it is very hard to figure out the keys - its inconsistent. 
The idea at first was to have an LLM generate these keys to search for places nearby and then pick out an activity based on that, but do to the limitations above, I opted to just use the LLM to generate activities. This worked very well actually, and I'm happy with the kind of responses it outputs. To minimize the possibility of hallucinations, I made the model for the LLM tone down its creativity. 
    