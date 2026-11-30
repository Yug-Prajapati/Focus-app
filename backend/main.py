from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message" : "Hello! buddy the Backend is allive"}

@app.get("/battery-levels")
def battery_levels():
  return ["low", "medium", "high"]

@app.get("/habits")
def habits():
  return [
     {
        "name" : "Read",
        "low" : "Read 1 Page",
        "medium" : "Read 15 minutes",
        "high" : "Read 1 Chapter",
     },
     {
        "name" : "Move",
        "low" : "Stretch for 1 minute",
        "medium" : "Walk 10 minutes",
        "high" : "Workout 30 minutes",
     },
  ]