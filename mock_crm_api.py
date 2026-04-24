from flask import Flask, request, jsonify
import sqlite3
import os

app = Flask(__name__)
DB_FILE = 'crm_database.db'

def init_db():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS leads (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            message TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

@app.route('/api/leads', methods=['POST'])
def create_lead():
    data = request.json
    if not data or not all(k in data for k in ('name', 'email', 'message')):
        return jsonify({'error': 'Missing required fields'}), 400
        
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('INSERT INTO leads (name, email, message) VALUES (?, ?, ?)',
              (data['name'], data['email'], data['message']))
    lead_id = c.lastrowid
    conn.commit()
    conn.close()
    
    print(f"[CRM API] YENI LEAD KAYDEDILDI -> ID: {lead_id}, Isim: {data['name']}")
    return jsonify({'status': 'success', 'lead_id': lead_id}), 201

@app.route('/api/leads', methods=['GET'])
def get_leads():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('SELECT id, name, email, message, created_at FROM leads ORDER BY id DESC')
    rows = c.fetchall()
    conn.close()
    
    leads = [{'id': r[0], 'name': r[1], 'email': r[2], 'message': r[3], 'created_at': r[4]} for r in rows]
    return jsonify(leads), 200

if __name__ == '__main__':
    init_db()
    print("Mock CRM API 5001 portunda baslatiliyor...")
    app.run(port=5001, debug=True, use_reloader=False)
