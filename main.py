from fastapi import FastAPI

app =FastAPI()

@app.get("/")
def home():
    return {"message" : "welcome to Health API"}
@app.get("/health")

def health_check():
    return {"status" : "healthy"}