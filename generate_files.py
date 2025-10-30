#!/usr/bin/env python3
"""
Script pour générer IMMÉDIATEMENT les fichiers physiques
"""

import os
import json
import shutil
from pathlib import Path

def create_database_files(project_id="demo_project"):
    """Crée les fichiers de base de données physiques"""
    
    # Dossier de sortie
    db_dir = Path("./generated_databases") / project_id
    db_dir.mkdir(parents=True, exist_ok=True)
    
    print(f"  Création des fichiers DB dans: {db_dir}")
    
    # Fichier SQL principal
    schema_sql = """
-- SCHEMA GÉNÉRÉ PAR KAIN 1.0
-- Projet: {project_id}

BEGIN;

-- Table Users
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    name VARCHAR(255),
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Table Products  
CREATE TABLE products (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    description TEXT,
    price DECIMAL(10,2) NOT NULL,
    category VARCHAR(100),
    stock INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Table Orders
CREATE TABLE orders (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    total DECIMAL(10,2) NOT NULL,
    status VARCHAR(50) DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Table Order Items
CREATE TABLE order_items (
    id SERIAL PRIMARY KEY,
    order_id INTEGER REFERENCES orders(id),
    product_id INTEGER REFERENCES products(id),
    quantity INTEGER NOT NULL,
    price DECIMAL(10,2) NOT NULL
);

COMMIT;
""".format(project_id=project_id)

    with open(db_dir / "schema.sql", "w", encoding="utf-8") as f:
        f.write(schema_sql)
    
    # Fichier de données de test
    seeders_sql = """
-- DONNÉES DE TEST GÉNÉRÉES PAR KAIN 1.0

BEGIN;

-- Users
INSERT INTO users (email, name, password_hash) VALUES 
('admin@example.com', 'Administrator', 'hashed_password_123'),
('user1@example.com', 'John Doe', 'hashed_password_456'),
('user2@example.com', 'Jane Smith', 'hashed_password_789');

-- Products
INSERT INTO products (name, description, price, category, stock) VALUES 
('Laptop Gaming', 'Ordinateur portable haute performance', 1299.99, 'Electronics', 15),
('Smartphone Pro', 'Smartphone dernière génération', 899.99, 'Electronics', 30),
('Casque Audio', 'Casque sans fil qualité studio', 199.99, 'Audio', 25),
('Sac à dos', 'Sac spacieux pour ordinateur portable', 79.99, 'Accessories', 50);

-- Orders
INSERT INTO orders (user_id, total, status) VALUES 
(1, 2199.98, 'completed'),
(2, 899.99, 'pending'),
(3, 279.98, 'shipped');

-- Order Items
INSERT INTO order_items (order_id, product_id, quantity, price) VALUES 
(1, 1, 1, 1299.99),
(1, 3, 1, 199.99),
(2, 2, 1, 899.99),
(3, 3, 1, 199.99),
(3, 4, 1, 79.99);

COMMIT;
"""
    with open(db_dir / "seeders.sql", "w", encoding="utf-8") as f:
        f.write(seeders_sql)
    
    # Fichier de migrations
    migrations_sql = """
-- MIGRATIONS GÉNÉRÉES PAR KAIN 1.0

BEGIN;

-- Index pour optimiser les performances
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_products_category ON products(category);
CREATE INDEX idx_orders_user_id ON orders(user_id);
CREATE INDEX idx_orders_status ON orders(status);
CREATE INDEX idx_order_items_order_id ON order_items(order_id);

-- Vues utiles
CREATE VIEW user_orders_summary AS
SELECT 
    u.id as user_id,
    u.email,
    u.name,
    COUNT(o.id) as total_orders,
    SUM(o.total) as total_spent
FROM users u
LEFT JOIN orders o ON u.id = o.user_id
GROUP BY u.id, u.email, u.name;

COMMIT;
"""
    with open(db_dir / "migrations.sql", "w", encoding="utf-8") as f:
        f.write(migrations_sql)
    
    # Configuration de la base
    db_config = {
        "project_id": project_id,
        "database_type": "postgresql",
        "tables": ["users", "products", "orders", "order_items"],
        "connection_string": "postgresql://username:password@localhost:5432/kain_db",
        "migration_commands": {
            "create_schema": "psql -f schema.sql",
            "apply_migrations": "psql -f migrations.sql", 
            "seed_data": "psql -f seeders.sql"
        },
        "api_endpoints": {
            "users": "/api/users",
            "products": "/api/products", 
            "orders": "/api/orders"
        }
    }
    
    with open(db_dir / "database_config.json", "w", encoding="utf-8") as f:
        json.dump(db_config, f, indent=2, ensure_ascii=False)
    
    print(" Fichiers de base de données créés!")
    return db_dir

def create_backend_files(project_id="demo_project"):
    """Crée les fichiers backend physiques"""
    
    backend_dir = Path("./generated_projects") / project_id
    backend_dir.mkdir(parents=True, exist_ok=True)
    
    print(f"  Création des fichiers backend dans: {backend_dir}")
    
    # Structure des dossiers
    (backend_dir / "src").mkdir(exist_ok=True)
    (backend_dir / "src" / "controllers").mkdir(exist_ok=True)
    (backend_dir / "src" / "models").mkdir(exist_ok=True)
    (backend_dir / "src" / "routes").mkdir(exist_ok=True)
    (backend_dir / "src" / "middlewares").mkdir(exist_ok=True)
    (backend_dir / "config").mkdir(exist_ok=True)
    (backend_dir / "docs").mkdir(exist_ok=True)
    
    # package.json
    package_json = {
        "name": f"kain-backend-{project_id}",
        "version": "1.0.0",
        "description": "Backend généré automatiquement par KAIN 1.0",
        "main": "src/app.js",
        "scripts": {
            "start": "node src/app.js",
            "dev": "nodemon src/app.js",
            "migrate": "node scripts/migrate.js"
        },
        "dependencies": {
            "express": "^4.18.0",
            "cors": "^2.8.5",
            "helmet": "^7.0.0",
            "mongoose": "^7.0.0",
            "jsonwebtoken": "^9.0.0",
            "bcryptjs": "^2.4.3",
            "joi": "^17.9.0"
        },
        "devDependencies": {
            "nodemon": "^2.0.0"
        }
    }
    
    with open(backend_dir / "package.json", "w", encoding="utf-8") as f:
        json.dump(package_json, f, indent=2)
    
    # app.js principal
    app_js = """
const express = require('express');
const cors = require('cors');
const helmet = require('helmet');
const mongoose = require('mongoose');

// Routes
const userRoutes = require('./src/routes/userRoutes');
const productRoutes = require('./src/routes/productRoutes'); 
const orderRoutes = require('./src/routes/orderRoutes');
const authRoutes = require('./src/routes/authRoutes');

const app = express();

// Middlewares
app.use(helmet());
app.use(cors());
app.use(express.json());

// Routes
app.use('/api/users', userRoutes);
app.use('/api/products', productRoutes);
app.use('/api/orders', orderRoutes);
app.use('/api/auth', authRoutes);

// Route santé
app.get('/health', (req, res) => {
    res.json({ 
        status: 'healthy',
        service: 'KAIN Generated Backend',
        timestamp: new Date().toISOString()
    });
});

// Route racine
app.get('/', (req, res) => {
    res.json({
        message: ' Backend généré par KAIN 1.0',
        version: '1.0.0',
        endpoints: ['/api/users', '/api/products', '/api/orders', '/api/auth']
    });
});

// Connexion base de données
const MONGODB_URI = process.env.MONGODB_URI || 'mongodb://localhost:27017/kain_db';
mongoose.connect(MONGODB_URI)
    .then(() => console.log(' Connecté à MongoDB'))
    .catch(err => console.error(' Erreur MongoDB:', err));

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
    console.log(` Serveur démarré sur le port ${PORT}`);
    console.log(` Documentation: http://localhost:${PORT}/`);
});

module.exports = app;
"""
    with open(backend_dir / "src" / "app.js", "w", encoding="utf-8") as f:
        f.write(app_js)
    
    # Exemple de contrôleur
    user_controller = """
const User = require('../models/User');

// Récupérer tous les utilisateurs
exports.getAllUsers = async (req, res) => {
    try {
        const users = await User.find().select('-password');
        res.json({
            success: true,
            count: users.length,
            data: users
        });
    } catch (error) {
        res.status(500).json({
            success: false,
            message: 'Erreur serveur',
            error: error.message
        });
    }
};

// Récupérer un utilisateur par ID
exports.getUserById = async (req, res) => {
    try {
        const user = await User.findById(req.params.id).select('-password');
        if (!user) {
            return res.status(404).json({
                success: false,
                message: 'Utilisateur non trouvé'
            });
        }
        res.json({
            success: true,
            data: user
        });
    } catch (error) {
        res.status(500).json({
            success: false,
            message: 'Erreur serveur',
            error: error.message
        });
    }
};

// Créer un utilisateur
exports.createUser = async (req, res) => {
    try {
        const user = new User(req.body);
        await user.save();
        
        res.status(201).json({
            success: true,
            message: 'Utilisateur créé avec succès',
            data: user
        });
    } catch (error) {
        res.status(400).json({
            success: false,
            message: 'Erreur de validation',
            error: error.message
        });
    }
};

// Mettre à jour un utilisateur
exports.updateUser = async (req, res) => {
    try {
        const user = await User.findByIdAndUpdate(
            req.params.id,
            req.body,
            { new: true, runValidators: true }
        ).select('-password');
        
        if (!user) {
            return res.status(404).json({
                success: false,
                message: 'Utilisateur non trouvé'
            });
        }
        
        res.json({
            success: true,
            message: 'Utilisateur mis à jour',
            data: user
        });
    } catch (error) {
        res.status(400).json({
            success: false,
            message: 'Erreur de mise à jour',
            error: error.message
        });
    }
};

// Supprimer un utilisateur
exports.deleteUser = async (req, res) => {
    try {
        const user = await User.findByIdAndDelete(req.params.id);
        
        if (!user) {
            return res.status(404).json({
                success: false,
                message: 'Utilisateur non trouvé'
            });
        }
        
        res.json({
            success: true,
            message: 'Utilisateur supprimé avec succès'
        });
    } catch (error) {
        res.status(500).json({
            success: false,
            message: 'Erreur serveur',
            error: error.message
        });
    }
};
"""
    with open(backend_dir / "src" / "controllers" / "userController.js", "w", encoding="utf-8") as f:
        f.write(user_controller)
    
    # Dockerfile
    dockerfile = """
# Image Node.js
FROM node:18-alpine

# Répertoire de travail
WORKDIR /app

# Copier les fichiers de dépendances
COPY package*.json ./

# Installer les dépendances
RUN npm install

# Copier le code source
COPY . .

# Exposer le port
EXPOSE 3000

# Commande de démarrage
CMD ["npm", "start"]
"""
    with open(backend_dir / "Dockerfile", "w", encoding="utf-8") as f:
        f.write(dockerfile)
    
    # docker-compose.yml
    docker_compose = """
version: '3.8'

services:
  app:
    build: .
    ports:
      - "3000:3000"
    environment:
      - NODE_ENV=production
      - MONGODB_URI=mongodb://mongodb:27017/kain_db
    depends_on:
      - mongodb
    restart: unless-stopped

  mongodb:
    image: mongo:6.0
    ports:
      - "27017:27017"
    environment:
      - MONGO_INITDB_DATABASE=kain_db
    volumes:
      - mongodb_data:/data/db
    restart: unless-stopped

volumes:
  mongodb_data:
"""
    with open(backend_dir / "docker-compose.yml", "w", encoding="utf-8") as f:
        f.write(docker_compose)
