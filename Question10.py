import requests
import json

try:
    response = requests.get("https://jsonplaceholder.typicode.com/users")
    
    if response.status_code == 200:
        users = response.json()
        
        for user in users:
            print(f"{user['name']}, {user['email']}, {user['phone']}")
        
        with open("users.json", "w") as f:
            json.dump(users, f)
        
        print(f"Total: {len(users)}")
    else:
        print("Error")
        
finally:
    print("task completed")
