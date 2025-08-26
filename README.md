# Flask Name Storage App

A Flask web application that allows users to enter their names and stores them in a MongoDB database via RESTful API endpoints.

## Features

- Modern, responsive web interface
- Text input form for entering names
- MongoDB database integration for persistent storage
- RESTful API endpoints for CRUD operations
- Real-time name list display with timestamps
- Delete functionality for stored names
- Error handling and user feedback
- Cross-origin resource sharing (CORS) support

## Prerequisites

- Python 3.7+
- MongoDB (local installation or MongoDB Atlas)

## Setup

1. **Install MongoDB** (if not already installed):
   - **macOS**: `brew install mongodb-community`
   - **Ubuntu**: `sudo apt-get install mongodb`
   - **Windows**: Download from [MongoDB website](https://www.mongodb.com/try/download/community)
   - **Or use MongoDB Atlas**: Sign up for a free cloud database

2. **Start MongoDB** (if using local installation):
   ```bash
   # macOS
   brew services start mongodb-community
   
   # Ubuntu
   sudo systemctl start mongod
   
   # Windows
   net start MongoDB
   ```

3. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure MongoDB connection** (optional):
   - For local MongoDB: No configuration needed (defaults to `mongodb://localhost:27017/`)
   - For MongoDB Atlas: Set the `MONGO_URI` environment variable:
     ```bash
     export MONGO_URI="mongodb+srv://username:password@cluster.mongodb.net/"
     ```

5. **Run the application**:
   ```bash
   python app.py
   ```

6. **Open your web browser and navigate to**:
   ```
   http://localhost:5000
   ```

## API Endpoints

### GET /api/names
Retrieve all stored names from the database.

**Response:**
```json
{
  "names": [
    {
      "name": "John Doe",
      "created_at": "2024-01-15T10:30:00.000Z"
    }
  ]
}
```

### POST /api/names
Add a new name to the database.

**Request Body:**
```json
{
  "name": "Jane Smith"
}
```

**Response:**
```json
{
  "message": "Name added successfully",
  "id": "507f1f77bcf86cd799439011",
  "name": "Jane Smith"
}
```

### DELETE /api/names/{name}
Delete a specific name from the database.

**Response:**
```json
{
  "message": "Name deleted successfully"
}
```

## Database Schema

The application uses a MongoDB collection called `names` with the following document structure:

```json
{
  "_id": "ObjectId",
  "name": "string",
  "created_at": "ISO 8601 timestamp"
}
```

## Error Handling

The application includes comprehensive error handling for:
- Database connection issues
- Duplicate name entries
- Invalid input validation
- Network connectivity problems

## Development

- Debug mode is enabled for development
- The application is accessible from any device on your network (host='0.0.0.0')
- Runs on port 5000 by default
- CORS is enabled for cross-origin requests

## Troubleshooting

1. **MongoDB Connection Error**: Ensure MongoDB is running and accessible
2. **Port Already in Use**: Change the port in `app.py` or kill the process using port 5000
3. **Permission Errors**: Ensure you have write permissions in the project directory
