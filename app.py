import os  # os is needed to read env variables
from fastapi import FastAPI # FastAPI is the web framework we are using
import uvicorn # uvicorn is the ASGI server we will use to run our FastAPI app
from dotenv import load_dotenv # load_dotenv is used to load environment variables from a .env file

# Load env variables
load_dotenv()

HOST = os.getenv("APP_HOST", "127.0.0.1")  # Default to 127.0.0.1 if APP_HOST is not set
PORT = int(os.getenv("APP_PORT", 8000)) # Default to 8000 if APP_PORT is not set, and convert it to an integer

# what is host and port?
# Host is the IP address or domain name where the server will be accessible.    
# Port is the number that identifies a specific process to which an Internet or other network message is to be forwarded when it arrives at a server. In this case, it will be the port on which our FastAPI app will listen for incoming requests.

# Create FastAPI app
app = FastAPI(title="Single File FastAPI")

@app.get("/")
def hello():
    return {"message": "CI/CD is working 🚀"}

# Run server using env port + host
if __name__ == "__main__":
    uvicorn.run(app, host=HOST, port=PORT, reload=True)