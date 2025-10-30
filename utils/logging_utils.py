"""
Utilitaires de logging KAIN 1.0
Configuration centralisée du logging
"""

import logging
import sys
from datetime import datetime
import os

def setup_logging(level=logging.INFO, log_file=None):
    """
    Configure le système de logging
    """
    # Créer le formateur
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # Configurer le logger racine
    logger = logging.getLogger()
    logger.setLevel(level)
    
    # Supprimer les handlers existants
    for handler in logger.handlers[:]:
        logger.removeHandler(handler)
    
    # Handler console
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)
    
    # Handler fichier si spécifié
    if log_file:
        # Créer le répertoire de logs si nécessaire
        log_dir = os.path.dirname(log_file)
        if log_dir and not os.path.exists(log_dir):
            os.makedirs(log_dir)
        
        file_handler = logging.FileHandler(log_file)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
    
    logging.info(" Système de logging configuré")

class KainLogger:
    """
    Logger personnalisé pour KAIN 1.0
    """
    
    def __init__(self, name):
        self.logger = logging.getLogger(name)
    
    def info(self, message, **kwargs):
        """Log niveau info"""
        self.logger.info(message, extra=kwargs)
    
    def error(self, message, **kwargs):
        """Log niveau error"""
        self.logger.error(message, extra=kwargs)
    
    def warning(self, message, **kwargs):
        """Log niveau warning"""
        self.logger.warning(message, extra=kwargs)
    
    def debug(self, message, **kwargs):
        """Log niveau debug"""
        self.logger.debug(message, extra=kwargs)
    
    def project_start(self, project_id, project_type):
        """Log de début de projet"""
        self.info(f" Début du projet {project_id} ({project_type})")
    
    def project_success(self, project_id, action):
        """Log de succès de projet"""
        self.info(f" {action} réussi pour le projet {project_id}")
    
    def project_error(self, project_id, action, error):
        """Log d'erreur de projet"""
        self.error(f" {action} échoué pour le projet {project_id}: {error}")
    
    def analysis_complete(self, project_id, components_count, endpoints_count):
        """Log d'analyse complète"""
        self.info(f" Analyse terminée pour {project_id}: {components_count} composants, {endpoints_count} endpoints")
    
    def generation_complete(self, project_id, generated_items):
        """Log de génération complète"""
        self.info(f" Génération terminée pour {project_id}: {generated_items} éléments générés")