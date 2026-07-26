from fastapi import FastAPI

app = FastAPI(
    title="Lost and Found Portal",
    description="A portal where users can report lost and found items.",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to the Lost and Found Portal"
    }


@app.get("/lost-items")
def get_lost_items():
    return {
        "message": "All lost items will be displayed here",
        "items": []
    }


@app.get("/found-items")
def get_found_items():
    return {
        "message": "All found items will be displayed here",
        "items": []
    }


@app.get("/users")
def get_users():
    return {
        "message": "All registered users will be displayed here",
        "users": []
    }


@app.get("/health")
def health_check():
    return {
        "status": "API is running successfully"
    }
