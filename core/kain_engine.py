"""
MOTEUR PRINCIPAL KAIN 1.0
Orchestre l'analyse, la génération et le déploiement
"""

import logging
import uuid
import os
from typing import Dict, List, Optional
from datetime import datetime

from config.settings import settings
from frontend_analyzer.code_analyzer import FrontendAnalyzer
from database_generator.ai_designer import AIDatabaseDesigner
from api_generator.route_generator import APIRouteGenerator
from deployment.docker_generator import DockerConfigGenerator
from utils.file_utils import ProjectManager

class KainEngine:
    """
    Moteur principal de Kain 1.0 - Orchestre toutes les opérations
    """
    
    def __init__(self):
        self.analyzer = FrontendAnalyzer()
        self.designer = AIDatabaseDesigner()
        self.api_generator = APIRouteGenerator()
        self.docker_generator = DockerConfigGenerator()
        self.project_manager = ProjectManager()
        
        self.projects = {}
        
        logging.info(" Moteur Kain 1.0 initialisé")
    
    def analyze_frontend_project(self, project_source: str, project_type: str = 'auto') -> Dict:
        """
        Analyse complète d'un projet frontend
        """
        project_id = str(uuid.uuid4())
        
        try:
            logging.info(f" Début analyse projet {project_id}")
            
            # Simulation d'analyse pour démonstration
            frontend_analysis = {
                "framework": "react",
                "components": [
                    {"name": "UserProfile", "type": "component", "props": ["user", "onUpdate"]},
                    {"name": "ProductList", "type": "component", "props": ["products", "onSelect"]}
                ],
                "api_calls": [
                    {"endpoint": "/api/users", "method": "GET"},
                    {"endpoint": "/api/products", "method": "GET"},
                    {"endpoint": "/api/orders", "method": "POST"}
                ],
                "data_models": [
                    {"name": "User", "fields": ["id", "name", "email"]},
                    {"name": "Product", "fields": ["id", "name", "price"]},
                    {"name": "Order", "fields": ["id", "userId", "products"]}
                ],
                "features": ["authentication", "shopping_cart", "real_time_updates"]
            }
            
            backend_recommendations = self._generate_backend_recommendations(frontend_analysis)
            
            project_data = {
                "project_id": project_id,
                "project_source": project_source,
                "frontend_analysis": frontend_analysis,
                "backend_recommendations": backend_recommendations,
                "status": "analyzed",
                "created_at": datetime.now().isoformat(),
                "generated_backend": None
            }
            
            self.projects[project_id] = project_data
            
            logging.info(f" Analyse terminée: {project_id}")
            
            return project_data
            
        except Exception as e:
            logging.error(f" Erreur analyse {project_id}: {e}")
            raise
    
    def generate_adaptive_backend(self, project_id: str, backend_type: str = 'auto') -> Dict:
        """
        Génère un backend adapté basé sur l'analyse frontend
        """
        if project_id not in self.projects:
            raise ValueError(f"Projet {project_id} non trouvé")
        
        project_data = self.projects[project_id]
        
        try:
            logging.info(f"🛠️ Génération backend pour {project_id}")
            
            # Conception base de données
            db_design = self.designer.design_database(
                project_data["frontend_analysis"],
                backend_type
            )
            
            # Génération API
            api_spec = self.api_generator.generate_api(
                project_data["frontend_analysis"],
                db_design
            )
            
            # Génération code complet
            generated_code = self._generate_complete_backend(
                db_design,
                api_spec,
                project_data["frontend_analysis"]
            )
            
            # Mise à jour projet
            project_data["generated_backend"] = {
                "database_design": db_design,
                "api_specification": api_spec,
                "generated_code": generated_code
            }
            project_data["status"] = "generated"
            
            logging.info(f" Backend généré: {project_id}")
            
            return {
                "project_id": project_id,
                "generated_code": generated_code,
                "deployment_ready": True
            }
            
        except Exception as e:
            logging.error(f" Erreur génération {project_id}: {e}")
            raise
    
    def get_project_status(self, project_id: str) -> Dict:
        """Statut d'un projet"""
        if project_id not in self.projects:
            raise ValueError("Projet non trouvé")
        
        project = self.projects[project_id]
        
        return {
            "project_id": project_id,
            "status": project["status"],
            "created_at": project["created_at"],
            "frontend_framework": project["frontend_analysis"].get("framework", "unknown"),
            "components_analyzed": len(project["frontend_analysis"].get("components", [])),
            "backend_generated": project["status"] == "generated"
        }
    
    def deploy_project(self, project_id: str, deployment_config: Dict) -> Dict:
        """Déploie un projet généré"""
        if project_id not in self.projects:
            raise ValueError("Projet non trouvé")
        
        project = self.projects[project_id]
        
        if project["status"] != "generated":
            raise ValueError("Backend non généré")
        
        try:
            logging.info(f" Déploiement projet {project_id}")
            
            deployment_result = {
                "status": "simulated_deployment",
                "url": f"https://{project_id}.kainapp.com",
                "deployment_id": str(uuid.uuid4()),
                "timestamp": datetime.now().isoformat(),
                "message": "Déploiement simulé - Configurez votre propre service de déploiement"
            }
            
            project["status"] = "deployed"
            project["deployment_info"] = deployment_result
            
            return deployment_result
            
        except Exception as e:
            logging.error(f" Erreur déploiement {project_id}: {e}")
            raise
    
    def _generate_backend_recommendations(self, frontend_analysis: Dict) -> Dict:
        """Génère des recommandations backend basées sur l'analyse"""
        framework = frontend_analysis.get("framework", "unknown")
        complexity = self._calculate_complexity_score(frontend_analysis)
        
        recommendations = {
            "recommended_stack": self._recommend_tech_stack(framework, complexity),
            "database_type": self._recommend_database_type(frontend_analysis),
            "architecture_pattern": self._recommend_architecture(frontend_analysis),
            "performance_considerations": self._generate_performance_tips(frontend_analysis)
        }
        
        return recommendations
    
    def _generate_complete_backend(self, db_design: Dict, api_spec: Dict, frontend_analysis: Dict) -> Dict:
        """Génère le code backend complet"""
        return {
            "database": {
                "schema": db_design["schema"],
                "migrations": db_design["migrations"],
                "seeders": db_design["seeders"]
            },
            "api": {
                "routes": api_spec["routes"],
                "controllers": api_spec["controllers"],
                "middlewares": api_spec["middlewares"]
            },
            "config": {
                "environment": self._generate_env_config(frontend_analysis),
                "docker": self._generate_docker_config(frontend_analysis)
            },
            "documentation": self._generate_documentation(frontend_analysis, db_design, api_spec)
        }
    
    def _calculate_complexity_score(self, analysis: Dict) -> int:
        """Calcule un score de complexité"""
        score = 0
        score += len(analysis.get("components", [])) * 2
        score += len(analysis.get("api_calls", [])) * 3
        score += len(analysis.get("data_models", [])) * 5
        return min(score, 100)
    
    def _recommend_tech_stack(self, framework: str, complexity: int) -> Dict:
        """Recommandation stack technique"""
        if complexity > 70:
            return {
                "backend": "nodejs",
                "framework": "nest",
                "database": "postgresql",
                "cache": "redis"
            }
        elif complexity > 30:
            return {
                "backend": "python", 
                "framework": "fastapi",
                "database": "mysql",
                "cache": "redis"
            }
        else:
            return {
                "backend": "nodejs",
                "framework": "express",
                "database": "sqlite",
                "cache": "memory"
            }
    
    def _recommend_database_type(self, analysis: Dict) -> str:
        """Recommandation type base de données"""
        if len(analysis.get("data_models", [])) > 10:
            return "postgresql"
        elif any("real_time" in feature for feature in analysis.get("features", [])):
            return "mongodb"
        else:
            return "mysql"
    
    def _recommend_architecture(self, analysis: Dict) -> str:
        """Recommandation architecture"""
        if len(analysis.get("components", [])) > 50:
            return "microservices"
        elif len(analysis.get("api_calls", [])) > 20:
            return "api_gateway"
        else:
            return "monolith"
    
    def _generate_performance_tips(self, analysis: Dict) -> List[str]:
        """Génération conseils performance"""
        tips = []
        
        if len(analysis.get("api_calls", [])) > 10:
            tips.append("Implémenter la mise en cache des requêtes fréquentes")
        
        if any("real_time" in feature for feature in analysis.get("features", [])):
            tips.append("Utiliser WebSockets pour les fonctionnalités temps réel")
        
        return tips
    
    def _generate_env_config(self, analysis: Dict) -> Dict:
        """Génération configuration environnement"""
        return {
            "database_url": "${DATABASE_URL}",
            "jwt_secret": "${JWT_SECRET}",
            "api_port": "5000",
            "node_env": "production"
        }
    
    def _generate_docker_config(self, analysis: Dict) -> Dict:
        """Génération configuration Docker"""
        return {
            "dockerfile": """
FROM node:18-alpine
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
EXPOSE 5000
CMD ["npm", "start"]
""",
            "docker_compose": """
version: '3.8'
services:
  app:
    build: .
    ports:
      - "5000:5000"
    environment:
      - DATABASE_URL=postgresql://user:pass@db:5432/app
  db:
    image: postgres:15
    environment:
      - POSTGRES_DB=app
"""
        }
    
    def _generate_documentation(self, frontend_analysis: Dict, db_design: Dict, api_spec: Dict) -> Dict:
        """Génération documentation"""
        return {
            "api_documentation": {
                "base_url": "http://localhost:5000/api",
                "endpoints": api_spec["routes"],
                "authentication": "JWT Bearer Token"
            },
            "database_documentation": {
                "tables": [table["name"] for table in db_design["schema"]["tables"]],
                "relationships": db_design["schema"].get("relationships", [])
            },
            "deployment_guide": {
                "steps": [
                    "1. Configurer les variables d'environnement",
                    "2. Lancer docker-compose up",
                    "3. Exécuter les migrations de base de données",
                    "4. Tester les endpoints API"
                ]
            }
        }