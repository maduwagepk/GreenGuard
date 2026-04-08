from flask import Flask, request, jsonify
from datetime import datetime

# Initialize the web server
app = Flask(__name__)

# Create an endpoint route that listens for POST requests
@app.route('/api/data', methods=['POST'])
def receive_tree_data():
    # 1. Catch the incoming JSON payload
    data = request.get_json()

    # 2. Check if the data exists
    if not data:
        return jsonify({"error": "No JSON payload found"}), 400

    # 3. Extract the variables sent by the ESP32
    tree_pitch = data.get('pitch')
    tree_roll = data.get('roll')
    
    # 4. Process or save the data (e.g., to a database or text file)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{timestamp}] ALERT: Tree moved! Pitch: {tree_pitch}, Roll: {tree_roll}\n"
    
    with open("tree_log.txt", "a") as log_file:
        log_file.write(log_entry)

    # 5. Print to server console for debugging
    print(log_entry)

    # 6. Send a 200 OK success response back to the SIM800L
    return jsonify({"status": "success", "message": "Data logged successfully"}), 200

# Run the server on port 80 (standard HTTP port)
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=80)