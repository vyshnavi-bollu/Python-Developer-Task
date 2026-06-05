import requests

try:
    # Fetch data from API
    response = requests.get("https://jsonplaceholder.typicode.com/users")

    # Check if request is successful
    response.raise_for_status()

    # Convert JSON response to Python object
    users = response.json()

    print("Users from API:\n")

    # Filtering/Search Logic
    for user in users:  
        if user["id"] <= 5:
            print(f"ID: {user['id']}")
            print(f"Name: {user['name']}")
            print(f"Email: {user['email']}")
            print("-" * 30)

except requests.exceptions.RequestException as e:
    print("API Error:", e)