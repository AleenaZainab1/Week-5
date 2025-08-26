import mongomock

# Fake MongoDB client (RAM me chalega)
client = mongomock.MongoClient()

db = client["mydatabase"]      # Database create
users = db["users"]            # Collection create

# Insert 3 users
users.insert_many([
    {"name": "Ali", "age": 22},
    {"name": "Sara", "age": 25},
    {"name": "Ahmed", "age": 28}
])

# Fetch & print
print("Inserted Users:")
for user in users.find():
    print(user)

