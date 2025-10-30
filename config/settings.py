"""
CONFIGURATION KAIN 1.0
Paramètres et constantes du système
"""

import os
from dataclasses import dataclass
from typing import Dict, List

@dataclass
class DatabaseConfig:
    """Configuration bases de données supportées"""
    SUPPORTED_DATABASES = {
        'sql': ['postgresql', 'mysql', 'sqlite'],
        'nosql': ['mongodb', 'redis', 'cassandra']
    }
    
    DEFAULT_DATABASE = 'postgresql'
    CONNECTION_TIMEOUT = 30
    MAX_CONNECTIONS = 20

@dataclass
class APIConfig:
    """Configuration API"""
    DEFAULT_PORT = 5000
    CORS_ORIGINS = ["http://localhost:3000", "http://localhost:5173"]
    RATE_LIMIT = "1000/hour"
    API_VERSION = "v1"

@dataclass
class AnalysisConfig:
    """Configuration analyse frontend"""
    SUPPORTED_FRAMEWORKS = ['react', 'vue', 'angular', 'svelte', 'nextjs', 'nuxtjs']
    MAX_FILE_SIZE = 50 * 1024 * 1024  # 50MB
    TIMEOUT_ANALYSIS = 300  # 5 minutes
    
    # Patterns de détection
    COMPONENT_PATTERNS = {
        'react': ['.jsx', '.tsx'],
        'vue': ['.vue'],
        'angular': ['.ts', '.component.ts'],
        'svelte': ['.svelte']
    }

@dataclass
class GenerationConfig:
    """Configuration génération"""
    OUTPUT_DIR = "./generated_projects"
    TEMPLATE_DIR = "./templates"
    BACKEND_OPTIONS = {
        'nodejs': ['express', 'nest', 'fastify'],
        'python': ['flask', 'fastapi', 'django'],
        'go': ['gin', 'echo'],
        'java': ['spring']
    }

@dataclass
class AIConfig:
    """Configuration IA"""
    MODEL_PROVIDER = "openai"
    API_KEY = os.getenv("KAIN_AI_API_KEY")
    MODEL_NAME = "gpt-4"
    MAX_TOKENS = 4000
    TEMPERATURE = 0.7

class KainSettings:
    """Classe principale de configuration"""
    
    def __init__(self):
        self.database = DatabaseConfig()
        self.api = APIConfig()
        self.analysis = AnalysisConfig()
        self.generation = GenerationConfig()
        self.ai = AIConfig()
    
    def validate(self) -> bool:
        """Validation de la configuration"""
        if self.ai.MODEL_PROVIDER != "local" and not self.ai.API_KEY:
            raise ValueError("Clé API IA requise")
        
        os.makedirs(self.generation.OUTPUT_DIR, exist_ok=True)
        os.makedirs(self.generation.TEMPLATE_DIR, exist_ok=True)
        
        return True

# Instance globale
settings = KainSettings()