"""
KAIN 1.0 - BACKEND IA AUTO-ADAPTATIF
Système intelligent d'analyse et génération automatique de backends
"""

import logging
import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from core.kain_engine import KainEngine
from utils.logging_utils import setup_logging

# Configuration logging
setup_logging()

app = Flask(__name__)
CORS(app)
kain_engine = KainEngine()

@app.route('/')
def home():
    """Page d'accueil Kain 1.0"""
    return jsonify({
        "message": " KAIN 1.0 - Backend IA Auto-Adaptatif",
        "version": "1.0.0",
        "status": "active",
        "endpoints": {
            "analyze_frontend": "/api/v1/analyze",
            "generate_backend": "/api/v1/generate",
            "project_status": "/api/v1/project/<project_id>",
            "deploy_project": "/api/v1/deploy/<project_id>"
        }
    })

@app.route('/api/v1/analyze', methods=['POST'])
def analyze_frontend():
    """
    Analyse un projet frontend et recommande une architecture backend
    """
    try:
        data = request.get_json()
        
        if not data or 'project_source' not in data:
            return jsonify({"error": "project_source requis"}), 400
        
        project_source = data['project_source']
        project_type = data.get('project_type', 'auto')
        
        logging.info(f" Analyse frontend: {project_type}")
        
        # Analyse du projet
        analysis_result = kain_engine.analyze_frontend_project(
            project_source, 
            project_type
        )
        
        return jsonify({
            "status": "success",
            "project_id": analysis_result["project_id"],
            "analysis": analysis_result["frontend_analysis"],
            "recommendations": analysis_result["backend_recommendations"]
        })
        
    except Exception as e:
        logging.error(f" Erreur analyse: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/api/v1/generate', methods=['POST'])
def generate_backend():
    """
    Génère un backend complet basé sur l'analyse frontend
    """
    try:
        data = request.get_json()
        
        if not data or 'project_id' not in data:
            return jsonify({"error": "project_id requis"}), 400
        
        project_id = data['project_id']
        backend_type = data.get('backend_type', 'auto')
        
        logging.info(f" Génération backend: {project_id}")
        
        # Génération backend
        generation_result = kain_engine.generate_adaptive_backend(
            project_id, 
            backend_type
        )
        
        return jsonify({
            "status": "success",
            "project_id": generation_result["project_id"],
            "backend_code": generation_result["generated_code"],
            "deployment_ready": generation_result["deployment_ready"]
        })
        
    except Exception as e:
        logging.error(f" Erreur génération: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/api/v1/project/<project_id>')
def get_project_status(project_id):
    """Statut d'un projet Kain"""
    try:
        status = kain_engine.get_project_status(project_id)
        return jsonify(status)
    except Exception as e:
        return jsonify({"error": str(e)}), 404

@app.route('/api/v1/deploy/<project_id>', methods=['POST'])
def deploy_project(project_id):
    """Déploiement d'un projet généré"""
    try:
        deployment_config = request.get_json() or {}
        result = kain_engine.deploy_project(project_id, deployment_config)
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/v1/health')
def health_check():
    """Health check du système"""
    return jsonify({
        "status": "healthy",
        "version": "1.0.0",
        "services": {
            "frontend_analyzer": "active",
            "database_generator": "active", 
            "api_generator": "active",
            "deployment_engine": "active"
        }
    })

if __name__ == '__main__':
    logging.info(" KAIN 1.0 - Démarrage du système...")
    
    # Utilise le port depuis les variables d'environnement ou 5001 par défaut
    port = int(os.environ.get('PORT', 5001))
    host = os.environ.get('HOST', '0.0.0.0')
    
    logging.info(f" Démarrage sur {host}:{port}")
    
    try:
        app.run(host=host, port=port, debug=True)
    except OSError as e:
        if "attempted to access a socket" in str(e):
            logging.error(f" Port {port} déjà utilisé. Essayez un autre port.")
            logging.info(" Essayez: set PORT=5001 && python main.py")
        else:
            raise e