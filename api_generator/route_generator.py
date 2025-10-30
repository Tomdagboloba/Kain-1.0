"""
Générateur de routes API KAIN 1.0
Crée les endpoints API basés sur l'analyse frontend
"""

import logging
from typing import Dict, List, Any

class APIRouteGenerator:
    """
    Génère les routes, contrôleurs et middlewares API
    """
    
    def __init__(self):
        self.supported_frameworks = ['express', 'fastapi', 'nest', 'flask']
        logging.info(" Générateur de routes API initialisé")
    
    def generate_api(self, frontend_analysis: Dict, db_design: Dict) -> Dict:
        """
        Génère la spécification API complète
        """
        try:
            logging.info(" Génération de l'API...")
            
            api_calls = frontend_analysis.get('api_calls', [])
            data_models = frontend_analysis.get('data_models', [])
            features = frontend_analysis.get('features', [])
            
            # Génère les routes basées sur les appels API détectés
            routes = self._generate_routes(api_calls, data_models, features)
            
            # Génère les contrôleurs
            controllers = self._generate_controllers(routes, data_models)
            
            # Génère les middlewares
            middlewares = self._generate_middlewares(features, routes)
            
            # Génère la documentation
            documentation = self._generate_documentation(routes, data_models)
            
            return {
                "routes": routes,
                "controllers": controllers,
                "middlewares": middlewares,
                "documentation": documentation,
                "security_spec": self._generate_security_specification(features)
            }
            
        except Exception as e:
            logging.error(f" Erreur génération API: {e}")
            return self._get_default_api()
    
    def _generate_routes(self, api_calls: List[Dict], data_models: List[Dict], features: List[str]) -> List[Dict]:
        """Génère les routes API"""
        routes = []
        
        # Routes CRUD basées sur les modèles de données
        for model in data_models:
            model_name = model.get('name', '').lower()
            model_routes = self._generate_crud_routes(model_name, model, features)
            routes.extend(model_routes)
        
        # Routes spécifiques basées sur les appels API détectés
        for api_call in api_calls:
            endpoint = api_call.get('endpoint', '')
            if not any(endpoint in route.get('path', '') for route in routes):
                custom_route = self._generate_custom_route(api_call, features)
                routes.append(custom_route)
        
        # Routes d'authentification si nécessaire
        if any('auth' in feature for feature in features):
            auth_routes = self._generate_auth_routes()
            routes.extend(auth_routes)
        
        return routes
    
    def _generate_crud_routes(self, model_name: str, model: Dict, features: List[str]) -> List[Dict]:
        """Génère les routes CRUD pour un modèle"""
        base_path = f"/api/{model_name}s"
        operations = model.get('operations', ['CREATE', 'READ', 'UPDATE', 'DELETE'])
        
        routes = []
        
        if 'READ' in operations:
            routes.extend([
                {
                    "path": base_path,
                    "method": "GET",
                    "description": f"Get all {model_name}s",
                    "controller": f"{model_name}Controller.getAll",
                    "middlewares": ["auth"] if any('auth' in feature for feature in features) else [],
                    "parameters": [
                        {"name": "page", "type": "query", "required": False, "description": "Page number"},
                        {"name": "limit", "type": "query", "required": False, "description": "Items per page"}
                    ],
                    "responses": {
                        "200": f"Array of {model_name} objects",
                        "401": "Unauthorized"
                    }
                },
                {
                    "path": f"{base_path}/:id",
                    "method": "GET", 
                    "description": f"Get {model_name} by ID",
                    "controller": f"{model_name}Controller.getById",
                    "middlewares": ["auth"] if any('auth' in feature for feature in features) else [],
                    "parameters": [
                        {"name": "id", "type": "path", "required": True, "description": f"{model_name} ID"}
                    ],
                    "responses": {
                        "200": f"{model_name} object",
                        "404": f"{model_name} not found"
                    }
                }
            ])
        
        if 'CREATE' in operations:
            routes.append({
                "path": base_path,
                "method": "POST",
                "description": f"Create new {model_name}",
                "controller": f"{model_name}Controller.create",
                "middlewares": ["auth", "validation"] if any('auth' in feature for feature in features) else ["validation"],
                "parameters": [
                    {"name": "body", "type": "body", "required": True, "description": f"{model_name} data"}
                ],
                "responses": {
                    "201": f"Created {model_name}",
                    "400": "Validation error"
                }
            })
        
        if 'UPDATE' in operations:
            routes.append({
                "path": f"{base_path}/:id",
                "method": "PUT",
                "description": f"Update {model_name}",
                "controller": f"{model_name}Controller.update",
                "middlewares": ["auth", "validation"] if any('auth' in feature for feature in features) else ["validation"],
                "parameters": [
                    {"name": "id", "type": "path", "required": True, "description": f"{model_name} ID"},
                    {"name": "body", "type": "body", "required": True, "description": f"Updated {model_name} data"}
                ],
                "responses": {
                    "200": f"Updated {model_name}",
                    "404": f"{model_name} not found"
                }
            })
        
        if 'DELETE' in operations:
            routes.append({
                "path": f"{base_path}/:id", 
                "method": "DELETE",
                "description": f"Delete {model_name}",
                "controller": f"{model_name}Controller.delete",
                "middlewares": ["auth"] if any('auth' in feature for feature in features) else [],
                "parameters": [
                    {"name": "id", "type": "path", "required": True, "description": f"{model_name} ID"}
                ],
                "responses": {
                    "204": "No content",
                    "404": f"{model_name} not found"
                }
            })
        
        return routes
    
    def _generate_custom_route(self, api_call: Dict, features: List[str]) -> Dict:
        """Génère une route personnalisée basée sur les appels API détectés"""
        endpoint = api_call.get('endpoint', '/api/unknown')
        methods = api_call.get('methods', ['GET'])
        
        return {
            "path": endpoint,
            "method": methods[0] if methods else 'GET',
            "description": f"Custom endpoint: {endpoint}",
            "controller": "CustomController.handle",
            "middlewares": ["auth"] if api_call.get('authentication') else [],
            "parameters": self._generate_route_parameters(api_call),
            "responses": {
                "200": "Success",
                "400": "Bad request",
                "401": "Unauthorized" if api_call.get('authentication') else None
            }
        }
    
    def _generate_auth_routes(self) -> List[Dict]:
        """Génère les routes d'authentification"""
        return [
            {
                "path": "/api/auth/register",
                "method": "POST",
                "description": "Register new user",
                "controller": "AuthController.register",
                "middlewares": ["validation"],
                "parameters": [
                    {"name": "body", "type": "body", "required": True, "description": "User registration data"}
                ],
                "responses": {
                    "201": "User created",
                    "400": "Validation error",
                    "409": "User already exists"
                }
            },
            {
                "path": "/api/auth/login",
                "method": "POST", 
                "description": "User login",
                "controller": "AuthController.login",
                "middlewares": ["validation"],
                "parameters": [
                    {"name": "body", "type": "body", "required": True, "description": "Login credentials"}
                ],
                "responses": {
                    "200": "Login successful",
                    "401": "Invalid credentials"
                }
            },
            {
                "path": "/api/auth/me",
                "method": "GET",
                "description": "Get current user profile", 
                "controller": "AuthController.getProfile",
                "middlewares": ["auth"],
                "parameters": [],
                "responses": {
                    "200": "User profile",
                    "401": "Unauthorized"
                }
            }
        ]
    
    def _generate_route_parameters(self, api_call: Dict) -> List[Dict]:
        """Génère les paramètres de route"""
        parameters = []
        payload = api_call.get('payload', [])
        
        for field in payload:
            parameters.append({
                "name": field,
                "type": "body",
                "required": True,
                "description": f"{field} field"
            })
        
        return parameters
    
    def _generate_controllers(self, routes: List[Dict], data_models: List[Dict]) -> List[Dict]:
        """Génère les contrôleurs"""
        controllers = []
        
        # Contrôleurs pour chaque modèle
        for model in data_models:
            model_name = model.get('name', '')
            controller = self._generate_model_controller(model_name, model)
            controllers.append(controller)
        
        # Contrôleur d'authentification
        auth_controller = self._generate_auth_controller()
        controllers.append(auth_controller)
        
        # Contrôleur custom
        custom_controller = self._generate_custom_controller()
        controllers.append(custom_controller)
        
        return controllers
    
    def _generate_model_controller(self, model_name: str, model: Dict) -> Dict:
        """Génère un contrôleur pour un modèle spécifique"""
        return {
            "name": f"{model_name}Controller",
            "methods": [
                {
                    "name": "getAll",
                    "description": f"Get all {model_name}s",
                    "parameters": ["req", "res"],
                    "logic": f"return {model_name.lower()}Service.findAll(req.query)"
                },
                {
                    "name": "getById", 
                    "description": f"Get {model_name} by ID",
                    "parameters": ["req", "res"],
                    "logic": f"return {model_name.lower()}Service.findById(req.params.id)"
                },
                {
                    "name": "create",
                    "description": f"Create new {model_name}",
                    "parameters": ["req", "res"], 
                    "logic": f"return {model_name.lower()}Service.create(req.body)"
                },
                {
                    "name": "update",
                    "description": f"Update {model_name}",
                    "parameters": ["req", "res"],
                    "logic": f"return {model_name.lower()}Service.update(req.params.id, req.body)"
                },
                {
                    "name": "delete",
                    "description": f"Delete {model_name}",
                    "parameters": ["req", "res"],
                    "logic": f"return {model_name.lower()}Service.delete(req.params.id)"
                }
            ]
        }
    
    def _generate_auth_controller(self) -> Dict:
        """Génère le contrôleur d'authentification"""
        return {
            "name": "AuthController",
            "methods": [
                {
                    "name": "register",
                    "description": "Register new user",
                    "parameters": ["req", "res"],
                    "logic": "return authService.register(req.body)"
                },
                {
                    "name": "login",
                    "description": "User login", 
                    "parameters": ["req", "res"],
                    "logic": "return authService.login(req.body)"
                },
                {
                    "name": "getProfile",
                    "description": "Get current user profile",
                    "parameters": ["req", "res"],
                    "logic": "return authService.getProfile(req.user)"
                }
            ]
        }
    
    def _generate_custom_controller(self) -> Dict:
        """Génère un contrôleur pour les routes personnalisées"""
        return {
            "name": "CustomController", 
            "methods": [
                {
                    "name": "handle",
                    "description": "Handle custom endpoint",
                    "parameters": ["req", "res"],
                    "logic": "// Custom business logic here\nreturn { success: true }"
                }
            ]
        }
    
    def _generate_middlewares(self, features: List[str], routes: List[Dict]) -> List[Dict]:
        """Génère les middlewares nécessaires"""
        middlewares = []
        
        # Middleware d'authentification
        if any('auth' in feature for feature in features):
            middlewares.append({
                "name": "auth",
                "description": "JWT authentication middleware",
                "code": """
function authMiddleware(req, res, next) {
    const token = req.headers.authorization?.split(' ')[1];
    if (!token) {
        return res.status(401).json({ error: 'No token provided' });
    }
    
    try {
        const decoded = jwt.verify(token, process.env.JWT_SECRET);
        req.user = decoded;
        next();
    } catch (error) {
        return res.status(401).json({ error: 'Invalid token' });
    }
}
"""
            })
        
        # Middleware de validation
        middlewares.append({
            "name": "validation",
            "description": "Request validation middleware", 
            "code": """
function validationMiddleware(schema) {
    return (req, res, next) => {
        const { error } = schema.validate(req.body);
        if (error) {
            return res.status(400).json({ error: error.details[0].message });
        }
        next();
    };
}
"""
        })
        
        # Middleware CORS
        middlewares.append({
            "name": "cors",
            "description": "CORS middleware",
            "code": """
function corsMiddleware(req, res, next) {
    res.header('Access-Control-Allow-Origin', process.env.ALLOWED_ORIGINS || '*');
    res.header('Access-Control-Allow-Methods', 'GET, POST, PUT, DELETE, OPTIONS');
    res.header('Access-Control-Allow-Headers', 'Content-Type, Authorization');
    next();
}
"""
        })
        
        return middlewares
    
    def _generate_documentation(self, routes: List[Dict], data_models: List[Dict]) -> Dict:
        """Génère la documentation API"""
        return {
            "openapi": "3.0.0",
            "info": {
                "title": "Generated API",
                "version": "1.0.0",
                "description": "Auto-generated API based on frontend analysis"
            },
            "paths": self._generate_openapi_paths(routes),
            "components": {
                "schemas": self._generate_openapi_schemas(data_models)
            }
        }
    
    def _generate_openapi_paths(self, routes: List[Dict]) -> Dict:
        """Génère les paths OpenAPI"""
        paths = {}
        
        for route in routes:
            path = route['path'].replace(':id', '{id}')
            method = route['method'].lower()
            
            if path not in paths:
                paths[path] = {}
            
            paths[path][method] = {
                "summary": route['description'],
                "parameters": [
                    {
                        "name": param['name'],
                        "in": param['type'],
                        "required": param['required'],
                        "description": param['description']
                    } for param in route.get('parameters', [])
                ],
                "responses": {
                    code: {"description": desc} 
                    for code, desc in route.get('responses', {}).items() 
                    if desc
                }
            }
        
        return paths
    
    def _generate_openapi_schemas(self, data_models: List[Dict]) -> Dict:
        """Génère les schémas OpenAPI"""
        schemas = {}
        
        for model in data_models:
            model_name = model.get('name', '')
            schemas[model_name] = {
                "type": "object",
                "properties": {
                    field: {"type": "string"} for field in model.get('fields', [])
                }
            }
        
        return schemas
    
    def _generate_security_specification(self, features: List[str]) -> Dict:
        """Génère la spécification de sécurité"""
        security_spec = {
            "authentication_required": any('auth' in feature for feature in features),
            "methods": []
        }
        
        if any('auth' in feature for feature in features):
            security_spec["methods"].append({
                "type": "JWT",
                "description": "JSON Web Token authentication",
                "implementation": "Bearer token in Authorization header"
            })
        
        return security_spec
    
    def _get_default_api(self) -> Dict:
        """Retourne une API par défaut en cas d'erreur"""
        return {
            "routes": [],
            "controllers": [],
            "middlewares": [],
            "documentation": {},
            "security_spec": {}
        }