from pymongo import MongoClient
from datetime import datetime
import os

# MongoDB configuration
MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017/')
DB_NAME = 'user_names_db'
COLLECTION_NAME = 'names'

# Initialize MongoDB connection
try:
    client = MongoClient(MONGO_URI)
    db = client[DB_NAME]
    names_collection = db[COLLECTION_NAME]
    print("Connected to MongoDB successfully!")
except Exception as e:
    print(f"Error connecting to MongoDB: {e}")
    names_collection = None

def get_all_names():
    """Get all names from the database"""
    if names_collection is None:
        raise Exception('Database not connected')
    
    return list(names_collection.find({}, {'_id': 0}))

def add_name(name):
    """Add a new name to the database"""
    if names_collection is None:
        raise Exception('Database not connected')
    
    name = name.strip()
    if not name:
        raise ValueError('Name is required')
    
    # Check if name already exists
    existing_name = names_collection.find_one({'name': name})
    if existing_name:
        raise ValueError('Name already exists')
    
    # Add name with timestamp
    name_doc = {
        'name': name,
        'created_at': datetime.utcnow().isoformat()
    }
    
    result = names_collection.insert_one(name_doc)
    return str(result.inserted_id)

def delete_name(name):
    """Delete a name from the database"""
    if names_collection is None:
        raise Exception('Database not connected')
    
    result = names_collection.delete_one({'name': name})
    
    if result.deleted_count == 0:
        raise ValueError('Name not found')
    
    return True

def update_name(old_name, new_name):
    """Update a name in the database"""
    if names_collection is None:
        raise Exception('Database not connected')
    
    old_name = old_name.strip()
    new_name = new_name.strip()
    
    if not old_name or not new_name:
        raise ValueError('Both old name and new name are required')
    
    # Check if old name exists
    existing_old = names_collection.find_one({'name': old_name})
    if not existing_old:
        raise ValueError('Name to update not found')
    
    # Check if new name already exists (and it's different from old name)
    if old_name != new_name:
        existing_new = names_collection.find_one({'name': new_name})
        if existing_new:
            raise ValueError('New name already exists')
    
    # Update the name
    result = names_collection.update_one(
        {'name': old_name},
        {
            '$set': {
                'name': new_name,
                'updated_at': datetime.utcnow().isoformat()
            }
        }
    )
    
    if result.modified_count == 0:
        raise ValueError('Failed to update name')
    
    return True
