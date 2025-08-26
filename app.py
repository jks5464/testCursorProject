from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import database

app = Flask(__name__)
CORS(app)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/names', methods=['GET'])
def get_names():
    """Get all names from the database"""
    try:
        names = database.get_all_names()
        return jsonify({'names': names})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/names', methods=['POST'])
def add_name():
    """Add a new name to the database"""
    try:
        data = request.get_json()
        name = data.get('name', '')
        
        name_id = database.add_name(name)
        
        return jsonify({
            'message': 'Name added successfully',
            'id': name_id,
            'name': name
        }), 201
        
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/names/<name>', methods=['DELETE'])
def delete_name(name):
    """Delete a name from the database"""
    try:
        database.delete_name(name)
        return jsonify({'message': 'Name deleted successfully'}), 200
        
    except ValueError as e:
        return jsonify({'error': str(e)}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/names/<name>', methods=['PUT'])
def update_name(name):
    """Update a name in the database"""
    try:
        data = request.get_json()
        new_name = data.get('new_name', '')
        
        database.update_name(name, new_name)
        
        return jsonify({
            'message': 'Name updated successfully',
            'old_name': name,
            'new_name': new_name
        }), 200
        
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
