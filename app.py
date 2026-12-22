from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import os

app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": "*"}})

DB_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'players.json')

def load_players():
    if not os.path.exists(DB_FILE):
        return []
    try:
        with open(DB_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except:
        return []

def save_players(players):
    with open(DB_FILE, 'w', encoding='utf-8') as f:
        json.dump(players, f, ensure_ascii=False, indent=2)

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "ok"}), 200

@app.route('/api/players', methods=['GET'])
def get_players():
    game = request.args.get('game')
    players = load_players()
    if game:
        players = [p for p in players if p.get('game') == game]
    return jsonify({"success": True, "players": players})

@app.route('/api/players', methods=['POST'])
def add_player():
    data = request.json
    nick = data.get('nick', '').strip()
    rank = data.get('rank', '').strip()
    game = data.get('game', '').strip()
    
    if not nick or not game:
        return jsonify({"success": False, "message": "Введи ник и игру"}), 400
    
    players = load_players()
    players.append({"nick": nick, "rank": rank, "game": game})
    save_players(players)
    return jsonify({"success": True, "message": "Анкета добавлена"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)