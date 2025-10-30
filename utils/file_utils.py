"""
Utilitaires de gestion de fichiers KAIN 1.0
"""

import os
import shutil
import json
import yaml
from typing import Dict, List, Any
import logging

class ProjectManager:
    """
    Gestionnaire de projets KAIN 1.0
    """
    
    def __init__(self, base_dir="./projects"):
        self.base_dir = base_dir
        os.makedirs(base_dir, exist_ok=True)
        logging.info(" Gestionnaire de projets initialisé")
    
    def prepare_project(self, project_source: str, project_type: str = 'auto') -> str:
        """
        Prépare un projet pour analyse
        """
        try:
            project_id = f"project_{hash(project_source) % 10000:04d}"
            project_path = os.path.join(self.base_dir, project_id)
            
            # Créer le répertoire du projet
            os.makedirs(project_path, exist_ok=True)
            
            # Si project_source est un chemin local
            if os.path.exists(project_source):
                self._copy_project_files(project_source, project_path)
            else:
                # Sinon, traiter comme des données de projet
                self._save_project_data(project_source, project_path)
            
            logging.info(f" Projet préparé: {project_path}")
            return project_path
            
        except Exception as e:
            logging.error(f" Erreur préparation projet: {e}")
            raise
    
    def save_generated_backend(self, project_id: str, backend_code: Dict) -> str:
        """
        Sauvegarde le backend généré
        """
        try:
            output_dir = f"./generated_projects/{project_id}"
            os.makedirs(output_dir, exist_ok=True)
            
            # Sauvegarde la structure complète
            self._save_backend_structure(output_dir, backend_code)
            
            # Crée un fichier README
            self._create_readme(output_dir, project_id, backend_code)
            
            logging.info(f" Backend sauvegardé: {output_dir}")
            return output_dir
            
        except Exception as e:
            logging.error(f" Erreur sauvegarde backend: {e}")
            raise
    
    def cleanup_project(self, project_id: str):
        """
        Nettoie les fichiers temporaires d'un projet
        """
        try:
            project_path = os.path.join(self.base_dir, project_id)
            if os.path.exists(project_path):
                shutil.rmtree(project_path)
                logging.info(f" Projet nettoyé: {project_id}")
        except Exception as e:
            logging.warning(f" Erreur nettoyage projet {project_id}: {e}")
    
    def _copy_project_files(self, source_path: str, dest_path: str):
        """Copie les fichiers du projet source"""
        if os.path.isdir(source_path):
            shutil.copytree(source_path, dest_path, dirs_exist_ok=True)
        else:
            shutil.copy2(source_path, dest_path)
    
    def _save_project_data(self, project_data: str, project_path: str):
        """Sauvegarde les données du projet"""
        data_file = os.path.join(project_path, "project_data.json")
        with open(data_file, 'w', encoding='utf-8') as f:
            json.dump({"source": project_data}, f, indent=2)
    
    def _save_backend_structure(self, output_dir: str, backend_code: Dict):
        """Sauvegarde la structure complète du backend"""
        # Sauvegarde la configuration
        config_dir = os.path.join(output_dir, "config")
        os.makedirs(config_dir, exist_ok=True)
        
        # Fichier environment
        env_config = backend_code.get('config', {}).get('environment', {})
        self._save_env_file(config_dir, env_config)
        
        # Configuration Docker
        docker_config = backend_code.get('config', {}).get('docker', {})
        self._save_docker_files(output_dir, docker_config)
        
        # Documentation
        docs_dir = os.path.join(output_dir, "docs")
        os.makedirs(docs_dir, exist_ok=True)
        self._save_documentation(docs_dir, backend_code.get('documentation', {}))
    
    def _save_env_file(self, config_dir: str, env_config: Dict):
        """Sauvegarde le fichier .env.example"""
        env_lines = []
        for key, value in env_config.items():
            env_lines.append(f"{key}={value}")
        
        env_file = os.path.join(config_dir, ".env.example")
        with open(env_file, 'w', encoding='utf-8') as f:
            f.write("\n".join(env_lines))
    
    def _save_docker_files(self, output_dir: str, docker_config: Dict):
        """Sauvegarde les fichiers Docker"""
        dockerfile_content = docker_config.get('dockerfile', '')
        if dockerfile_content:
            with open(os.path.join(output_dir, "Dockerfile"), 'w', encoding='utf-8') as f:
                f.write(dockerfile_content.strip())
        
        compose_content = docker_config.get('docker_compose', '')
        if compose_content:
            with open(os.path.join(output_dir, "docker-compose.yml"), 'w', encoding='utf-8') as f:
                f.write(compose_content.strip())
    
    def _save_documentation(self, docs_dir: str, documentation: Dict):
        """Sauvegarde la documentation"""
        # Documentation API
        api_docs = documentation.get('api_documentation', {})
        with open(os.path.join(docs_dir, "API.md"), 'w', encoding='utf-8') as f:
            f.write("# API Documentation\n\n")
            f.write(f"Base URL: {api_docs.get('base_url', '')}\n\n")
            f.write("## Endpoints\n\n")
            for endpoint in api_docs.get('endpoints', []):
                f.write(f"### {endpoint.get('path', '')} [{endpoint.get('method', '')}]\n")
                f.write(f"{endpoint.get('description', '')}\n\n")
        
        # Guide de déploiement
        deployment_guide = documentation.get('deployment_guide', {})
        with open(os.path.join(docs_dir, "DEPLOYMENT.md"), 'w', encoding='utf-8') as f:
            f.write("# Deployment Guide\n\n")
            for step in deployment_guide.get('steps', []):
                f.write(f"{step}\n")
    
    def _create_readme(self, output_dir: str, project_id: str, backend_code: Dict):
        """Crée le fichier README"""
        readme_content = f"""# Generated Backend - {project_id}

""## Visualisation
Ce Backend est automatiquement généré par KAIN 1.0 basé sur de l'analyse frontend.

## Structure du Project. """