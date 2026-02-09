import json

def load_user():
    users = None

    try:
        with open("users.json","r") as file:
            users = json.load(file)
    except FileNotFoundError as e:
        print(e)
    except Exception as e:
        print(e)
    
    return users

def save_data(data):
    with open('users.json','w') as f:
        json.dump(data,f)