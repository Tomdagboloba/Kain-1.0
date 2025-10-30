"""
Générateur Docker KAIN 1.0
Crée les configurations Docker pour le déploiement
"""

import logging
from typing import Dict, List

class DockerConfigGenerator:
    """
    Génère les configurations Docker et Docker Compose
    """
    
    def __init__(self):
        self.supported_services = ['postgresql', 'mysql', 'mongodb', 'redis', 'node', 'python']
        logging.info(" Générateur Docker initialisé")
    
    def generate_config(self, frontend_analysis: Dict, generated_backend: Dict) -> Dict:
        """
        Génère la configuration Docker complète
        """
        try:
            logging.info(" Génération configuration Docker...")
            
            backend_type = generated_backend.get('database_type', 'postgresql')
            features = frontend_analysis.get('features', [])
            
            dockerfile = self._generate_dockerfile(backend_type, features)
            docker_compose = self._generate_docker_compose(backend_type, features)
            
            return {
                "dockerfile": dockerfile,
                "docker_compose": docker_compose,
                "deployment_guide": self._generate_deployment_guide(backend_type, features)
            }
            
        except Exception as e:
            logging.error(f" Erreur génération Docker: {e}")
            return self._get_default_docker_config()
    
    def _generate_dockerfile(self, backend_type: str, features: List[str]) -> str:
        """Génère le Dockerfile"""
        if backend_type in ['nodejs', 'express', 'nest']:
            return self._generate_node_dockerfile(features)
        elif backend_type in ['python', 'flask', 'fastapi']:
            return self._generate_python_dockerfile(features)
        else:
            return self._generate_node_dockerfile(features)  # Par défaut
    
    def _generate_node_dockerfile(self, features: List[str]) -> str:
        """Génère un Dockerfile pour Node.js"""
        return """# Build stage
FROM node:18-alpine AS builder
WORKDIR /app
COPY package*.json ./
RUN npm ci --only=production

# Production stage
FROM node:18-alpine AS runtime
WORKDIR /app

# Create non-root user
RUN addgroup -g 1001 -S nodejs
RUN adduser -S nextjs -u 1001

# Copy built application
COPY --from=builder --chown=nextjs:nodejs /app/node_modules ./node_modules
COPY --chown=nextjs:nodejs . .

USER nextjs

EXPOSE 3000

ENV PORT 3000
ENV HOSTNAME "0.0.0.0"

CMD ["npm", "start"]
"""
    
    def _generate_python_dockerfile(self, features: List[str]) -> str:
        """Génère un Dockerfile pour Python"""
        return """# Build stage
FROM python:3.11-slim AS builder
WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Production stage  
FROM python:3.11-slim AS runtime
WORKDIR /app

# Create non-root user
RUN groupadd -r appuser && useradd -r -g appuser appuser

# Copy built application
COPY --from=builder /usr/local/lib/python3.11/site-packages /usr/local/lib/python3.11/site-packages
COPY --chown=appuser:appuser . .

USER appuser

EXPOSE 8000

ENV PORT 8000
ENV HOST "0.0.0.0"

CMD ["python", "app.py"]
"""
    
    def _generate_docker_compose(self, backend_type: str, features: List[str]) -> str:
        """Génère le docker-compose.yml"""
        services = self._generate_services(backend_type, features)
        
        return f"""version: '3.8'

services:
  app:
    build: 
      context: .
      dockerfile: Dockerfile
    ports:
      - "3000:3000"
    environment:
      - NODE_ENV=production
      - DATABASE_URL=postgresql://user:password@db:5432/app
      - REDIS_URL=redis://redis:6379
    depends_on:
      - db
      - redis
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:3000/health"]
      interval: 30s
      timeout: 10s
      retries: 3

{services}

networks:
  default:
    name: kain-network
"""
    
    def _generate_services(self, backend_type: str, features: List[str]) -> str:
        """Génère les services Docker Compose"""
        services = []
        
        # Service de base de données
        db_service = """
  db:
    image: postgres:15
    environment:
      - POSTGRES_DB=app
      - POSTGRES_USER=user
      - POSTGRES_PASSWORD=password
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
    restart: unless-stopped
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U user -d app"]
      interval: 30s
      timeout: 10s
      retries: 3
"""
        services.append(db_service)
        
        # Service Redis si nécessaire
        if any('cache' in feature or 'session' in feature for feature in features):
            redis_service = """
  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 30s
      timeout: 10s
      retries: 3
"""
            services.append(redis_service)
        
        return "\n".join(services) + self._generate_volumes(features)
    
    def _generate_volumes(self, features: List[str]) -> str:
        """Génère les volumes Docker"""
        volumes = ["postgres_data:"]
        
        if any('cache' in feature or 'session' in feature for feature in features):
            volumes.append("redis_data:")
        
        return f"""
volumes:
{chr(10).join('  ' + volume for volume in volumes)}
"""
    
    def _generate_deployment_guide(self, backend_type: str, features: List[str]) -> Dict:
        """Génère le guide de déploiement"""
        return {
            "steps": [
                "1. Build the Docker image: `docker-compose build`",
                "2. Start the services: `docker-compose up -d`",
                "3. Check service status: `docker-compose ps`",
                "4. View logs: `docker-compose logs -f app`",
                "5. Run database migrations: `docker-compose exec app npm run migrate`",
                "6. Access the application at http://localhost:3000"
            ],
            "management_commands": [
                "Stop services: `docker-compose down`",
                "Restart services: `docker-compose restart`",
                "View all logs: `docker-compose logs`",
                "Scale services: `docker-compose up -d --scale app=3`"
            ],
            "troubleshooting": [
                "Check container status: `docker ps`",
                "Inspect container: `docker exec -it <container_id> bash`",
                "View resource usage: `docker stats`",
                "Clean up unused resources: `docker system prune`"
            ]
        }
    
    def _get_default_docker_config(self) -> Dict:
        """Retourne une configuration Docker par défaut"""
        return {
            "dockerfile": """FROM node:18-alpine
WORKDIR /app
COPY . .
RUN npm install
EXPOSE 3000
CMD ["npm", "start"]""",
            "docker_compose": """version: '3.8'
services:
  app:
    build: .
    ports:
      - "3000:3000"
  db:
    image: postgres:15
    environment:
      - POSTGRES_DB=app""",
            "deployment_guide": {
                "steps": ["1. docker-compose up -d"],
                "management_commands": [],
                "troubleshooting": []
            }
        }