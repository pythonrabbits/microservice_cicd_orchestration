SERVICE_NAME = "user_service"

def get_user_profile(user_id):
    return {"id": user_id, "name": "Unknown"}

if __name__ == "__main__":
    print(f"Starting {SERVICE_NAME}...")