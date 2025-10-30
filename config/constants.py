"""
Constantes KAIN 1.0
"""

# Types de projets supportés
SUPPORTED_PROJECT_TYPES = [
    'react', 'vue', 'angular', 'svelte', 
    'nextjs', 'nuxtjs', 'auto'
]

# Patterns de fichiers
FILE_PATTERNS = {
    'package.json': ['dependencies', 'devDependencies', 'scripts'],
    'component': ['.jsx', '.tsx', '.vue', '.svelte'],
    'api': ['fetch', 'axios', 'http', 'api'],
    'config': ['.env', 'config.js', 'settings.py']
}

# Templates backend
BACKEND_TEMPLATES = {
    'nodejs': {
        'express': {
            'structure': ['src/', 'src/routes/', 'src/controllers/', 'src/models/'],
            'entry_point': 'src/app.js'
        },
        'nest': {
            'structure': ['src/', 'src/modules/', 'src/controllers/', 'src/entities/'],
            'entry_point': 'src/main.ts'
        }
    },
    'python': {
        'flask': {
            'structure': ['app/', 'app/routes/', 'app/models/', 'app/utils/'],
            'entry_point': 'app.py'
        },
        'fastapi': {
            'structure': ['app/', 'app/routers/', 'app/models/', 'app/database/'],
            'entry_point': 'main.py'
        }
    }
}

# Codes d'erreur
ERROR_CODES = {
    'ANALYSIS_FAILED': 'ANALYSIS_001',
    'GENERATION_FAILED': 'GENERATION_001',
    'DEPLOYMENT_FAILED': 'DEPLOYMENT_001',
    'PROJECT_NOT_FOUND': 'PROJECT_002'
}