#!/usr/bin/env python3
"""
Serveur de test pour KAIN 1.0 - Simule le backend généré
"""

from flask import Flask, jsonify, request
from flask_cors import CORS
import logging
from datetime import datetime

# Configuration logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')

app = Flask(__name__)
CORS(app)

# Données simulées
users = [
    {"id": 1, "name": "John Doe", "email": "john@example.com", "role": "user"},
    {"id": 2, "name": "Jane Smith", "email": "jane@example.com", "role": "admin"},
    {"id": 3, "name": "Bob Wilson", "email": "bob@example.com", "role": "user"}
]

products = [
    {"id": 1, "name": "Laptop Gaming", "price": 1299.99, "category": "Electronics", "stock": 15},
    {"id": 2, "name": "Smartphone Pro", "price": 899.99, "category": "Electronics", "stock": 30},
    {"id": 3, "name": "Casque Audio", "price": 199.99, "category": "Audio", "stock": 25}
]

orders = [
    {"id": 1, "user_id": 1, "products": [1, 3], "total": 1499.98, "status": "completed"},
    {"id": 2, "user_id": 2, "products": [2], "total": 899.99, "status": "pending"}
]

@app.route('/')
def home():
    return jsonify({
        "message": " Backend KAIN 1.0 - Mode Démo",
        "version": "1.0.0",
        "timestamp": datetime.now().isoformat(),
        "endpoints": {
            "users": "/api/users",
            "products": "/api/products", 
            "orders": "/api/orders",
            "health": "/health"
        }
    })

@app.route('/health')
def health():
    return jsonify({
        "status": "healthy",
        "service": "KAIN 1.0 Demo Backend",
        "timestamp": datetime.now().isoformat()
    })

@app.route('/api/users')
def get_users():
    return jsonify({
        "success": True,
        "count": len(users),
        "data": users
    })

@app.route('/api/users/<int:user_id>')
def get_user(user_id):
    user = next((u for u in users if u["id"] == user_id), None)
    if user:
        return jsonify({"success": True, "data": user})
    return jsonify({"success": False, "message": "User not found"}), 404

@app.route('/api/products')
def get_products():
    category = request.args.get('category')
    if category:
        filtered_products = [p for p in products if p["category"].lower() == category.lower()]
        return jsonify({"success": True, "count": len(filtered_products), "data": filtered_products})
    
    return jsonify({
        "success": True,
        "count": len(products),
        "data": products
    })

@app.route('/api/products/<int:product_id>')
def get_product(product_id):
    product = next((p for p in products if p["id"] == product_id), None)
    if product:
        return jsonify({"success": True, "data": product})
    return jsonify({"success": False, "message": "Product not found"}), 404

@app.route('/api/orders')
def get_orders():
    return jsonify({
        "success": True,
        "count": len(orders),
        "data": orders
    })

@app.route('/api/orders/<int:order_id>')
def get_order(order_id):
    order = next((o for o in orders if o["id"] == order_id), None)
    if order:
        return jsonify({"success": True, "data": order})
    return jsonify({"success": False, "message": "Order not found"}), 404

@app.route('/api/auth/login', methods=['POST'])
def login():
    data = request.get_json()
    email = data.get('email', '')
    password = data.get('password', '')
    
    # Simulation d'authentification
    user = next((u for u in users if u["email"] == email), None)
    if user and password == "demo123":  # Mot de passe de démo
        return jsonify({
            "success": True,
            "message": "Login successful",
            "token": "demo_jwt_token_12345",
            "user": {"id": user["id"], "name": user["name"], "email": user["email"]}
        })
    
    return jsonify({"success": False, "message": "Invalid credentials"}), 401

@app.route('/api/auth/register', methods=['POST'])
def register():
    data = request.get_json()
    
    new_user = {
        "id": len(users) + 1,
        "name": data.get('name', ''),
        "email": data.get('email', ''),
        "role": "user"
    }
    
    users.append(new_user)
    
    return jsonify({
        "success": True,
        "message": "User registered successfully",
        "user": new_user
    }), 201

if __name__ == '__main__':
    logging.info(" Démarrage du serveur de démo KAIN 1.0...")
    logging.info(" API disponible sur: http://localhost:5002")
    logging.info(" Testez avec: curl http://localhost:5002/health")
    
    app.run(host='0.0.0.0', port=5002, debug=True)