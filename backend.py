from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Simulated in-memory storage
players = {}
leaderboard = []

@app.route('/api/register', methods=['POST'])
def register():
    data = request.get_json()
    name = data.get('name')
    player_id = len(players) + 1
    players[player_id] = name
    return jsonify({'player_id': player_id})

@app.route('/api/save_score', methods=['POST'])
def save_score():
    data = request.get_json()
    player_id = data.get('player_id')
    score = data.get('score')
    time_taken = data.get('time')
    name = players.get(player_id, f"Player{player_id}")
    leaderboard.append((name, score, time_taken))
    return jsonify({"message": "Score saved"})

@app.route('/api/leaderboard', methods=['GET'])
def get_leaderboard():
    sorted_leaderboard = sorted(leaderboard, key=lambda x: (-x[1], x[2]))  # Highest score, then fastest time
    return jsonify(sorted_leaderboard[:10])  # Return top 10

if __name__ == '__main__':
    app.run(port=5000)
