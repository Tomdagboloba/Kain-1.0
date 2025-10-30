"""
Gestionnaire adaptatif KAIN 1.0
Système d'apprentissage et d'adaptation automatique
"""

import logging
import json
from typing import Dict, List, Any
from datetime import datetime

class AdaptiveManager:
    """
    Gère l'apprentissage et l'adaptation du système basé sur les projets traités
    """
    
    def __init__(self):
        self.learning_data = {}
        self.patterns = {}
        self.performance_metrics = {}
        
        logging.info(" Gestionnaire adaptatif initialisé")
    
    def record_project_pattern(self, project_data: Dict, generated_backend: Dict):
        """
        Enregistre les patterns d'un projet pour apprentissage futur
        """
        try:
            project_id = project_data["project_id"]
            framework = project_data["frontend_analysis"].get("framework")
            
            if framework not in self.learning_data:
                self.learning_data[framework] = []
            
            pattern = {
                "project_id": project_id,
                "timestamp": datetime.now().isoformat(),
                "frontend_complexity": len(project_data["frontend_analysis"].get("components", [])),
                "api_endpoints": len(project_data["frontend_analysis"].get("api_calls", [])),
                "data_models": len(project_data["frontend_analysis"].get("data_models", [])),
                "generated_stack": generated_backend.get("recommended_stack", {}),
                "performance_score": 0  # À calculer après déploiement
            }
            
            self.learning_data[framework].append(pattern)
            
            # Mise à jour des patterns
            self._update_framework_patterns(framework)
            
            logging.info(f" Pattern enregistré pour {framework}")
            
        except Exception as e:
            logging.error(f" Erreur enregistrement pattern: {e}")
    
    def get_optimized_recommendations(self, framework: str, complexity: int) -> Dict:
        """
        Retourne des recommandations optimisées basées sur l'apprentissage
        """
        try:
            if framework in self.patterns:
                framework_patterns = self.patterns[framework]
                
                # Trouve le pattern le plus similaire
                best_match = self._find_best_pattern_match(framework, complexity)
                
                if best_match:
                    return best_match["generated_stack"]
            
            # Retourne des recommandations par défaut si pas d'apprentissage
            return self._get_default_recommendations(framework, complexity)
            
        except Exception as e:
            logging.error(f" Erreur recommandations optimisées: {e}")
            return self._get_default_recommendations(framework, complexity)
    
    def record_performance_metrics(self, project_id: str, metrics: Dict):
        """
        Enregistre les métriques de performance d'un projet déployé
        """
        try:
            self.performance_metrics[project_id] = {
                **metrics,
                "recorded_at": datetime.now().isoformat()
            }
            
            # Met à jour les scores d'apprentissage
            self._update_learning_scores(project_id, metrics)
            
            logging.info(f" Métriques performance enregistrées pour {project_id}")
            
        except Exception as e:
            logging.error(f" Erreur enregistrement métriques: {e}")
    
    def _update_framework_patterns(self, framework: str):
        """Met à jour les patterns pour un framework donné"""
        patterns = self.learning_data.get(framework, [])
        
        if not patterns:
            return
        
        # Analyse les patterns les plus performants
        successful_patterns = [p for p in patterns if p.get("performance_score", 0) > 0.7]
        
        if successful_patterns:
            # Calcule la configuration moyenne des projets performants
            avg_complexity = sum(p["frontend_complexity"] for p in successful_patterns) / len(successful_patterns)
            common_stack = self._calculate_common_stack(successful_patterns)
            
            self.patterns[framework] = {
                "avg_complexity": avg_complexity,
                "recommended_stack": common_stack,
                "success_rate": len(successful_patterns) / len(patterns),
                "sample_size": len(patterns)
            }
    
    def _find_best_pattern_match(self, framework: str, complexity: int) -> Dict:
        """Trouve le pattern le plus similaire"""
        framework_patterns = self.learning_data.get(framework, [])
        
        if not framework_patterns:
            return None
        
        # Trouve le pattern avec la complexité la plus proche
        best_match = min(
            framework_patterns,
            key=lambda x: abs(x["frontend_complexity"] - complexity)
        )
        
        return best_match
    
    def _calculate_common_stack(self, patterns: List[Dict]) -> Dict:
        """Calcule la stack la plus commune parmi les patterns"""
        if not patterns:
            return {}
        
        stack_counts = {}
        
        for pattern in patterns:
            stack = json.dumps(pattern.get("generated_stack", {}))
            stack_counts[stack] = stack_counts.get(stack, 0) + 1
        
        # Retourne la stack la plus fréquente
        most_common_stack = max(stack_counts.items(), key=lambda x: x[1])
        return json.loads(most_common_stack[0])
    
    def _get_default_recommendations(self, framework: str, complexity: int) -> Dict:
        """Recommandations par défaut basées sur la complexité"""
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
    
    def _update_learning_scores(self, project_id: str, metrics: Dict):
        """Met à jour les scores d'apprentissage basés sur les métriques"""
        # Trouve le projet dans les données d'apprentissage
        for framework, patterns in self.learning_data.items():
            for pattern in patterns:
                if pattern["project_id"] == project_id:
                    # Calcule un score basé sur les métriques de performance
                    performance_score = self._calculate_performance_score(metrics)
                    pattern["performance_score"] = performance_score
                    
                    # Met à jour les patterns
                    self._update_framework_patterns(framework)
                    break
    
    def _calculate_performance_score(self, metrics: Dict) -> float:
        """Calcule un score de performance basé sur les métriques"""
        score = 0.0
        
        # Exemple de calcul basé sur différentes métriques
        if metrics.get("response_time") < 100:  # ms
            score += 0.3
        elif metrics.get("response_time") < 500:
            score += 0.2
        else:
            score += 0.1
        
        if metrics.get("availability", 0) > 0.99:
            score += 0.4
        elif metrics.get("availability", 0) > 0.95:
            score += 0.3
        else:
            score += 0.1
        
        if metrics.get("error_rate", 0) < 0.01:
            score += 0.3
        elif metrics.get("error_rate", 0) < 0.05:
            score += 0.2
        else:
            score += 0.1
        
        return min(score, 1.0)
    
    def get_learning_insights(self) -> Dict:
        """Retourne des insights d'apprentissage"""
        insights = {
            "total_projects_learned": sum(len(patterns) for patterns in self.learning_data.values()),
            "frameworks_analyzed": list(self.learning_data.keys()),
            "pattern_effectiveness": {}
        }
        
        for framework, patterns in self.patterns.items():
            insights["pattern_effectiveness"][framework] = {
                "success_rate": patterns.get("success_rate", 0),
                "sample_size": patterns.get("sample_size", 0),
                "recommended_stack": patterns.get("recommended_stack", {})
            }
        
        return insights