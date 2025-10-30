"""
Détecteur de frameworks KAIN 1.0
Identifie les frameworks et bibliothèques utilisés
"""

import os
import json
import logging
from typing import Dict, List, Optional

class FrameworkDetector:
    """
    Détecte les frameworks frontend et leurs configurations
    """
    
    def __init__(self):
        self.framework_indicators = {
            'react': ['react', 'react-dom', 'jsx', 'tsx'],
            'vue': ['vue', '@vue/', '.vue'],
            'angular': ['@angular/core', 'ng-', '.component.ts'],
            'svelte': ['svelte', '.svelte'],
            'nextjs': ['next', 'next/'],
            'nuxtjs': ['nuxt', 'nuxt/']
        }
        logging.info("🔧 Détecteur de frameworks initialisé")
    
    def detect_from_package_json(self, package_json_path: str) -> Dict:
        """
        Détecte le framework à partir du package.json
        """
        try:
            if not os.path.exists(package_json_path):
                return {"framework": "unknown", "confidence": 0}
            
            with open(package_json_path, 'r', encoding='utf-8') as f:
                package_data = json.load(f)
            
            dependencies = {**package_data.get('dependencies', {}), 
                          **package_data.get('devDependencies', {})}
            
            return self._analyze_dependencies(dependencies)
            
        except Exception as e:
            logging.error(f" Erreur détection package.json: {e}")
            return {"framework": "unknown", "confidence": 0}
    
    def detect_from_file_structure(self, project_path: str) -> Dict:
        """
        Détecte le framework à partir de la structure de fichiers
        """
        try:
            framework_scores = {framework: 0 for framework in self.framework_indicators.keys()}
            
            for root, dirs, files in os.walk(project_path):
                for file in files:
                    file_path = os.path.join(root, file)
                    relative_path = os.path.relpath(file_path, project_path)
                    
                    # Score basé sur les extensions
                    for framework, indicators in self.framework_indicators.items():
                        for indicator in indicators:
                            if indicator in relative_path.lower():
                                framework_scores[framework] += 1
            
            # Trouve le framework avec le score le plus élevé
            best_framework = max(framework_scores.items(), key=lambda x: x[1])
            
            return {
                "framework": best_framework[0] if best_framework[1] > 0 else "unknown",
                "confidence": min(best_framework[1] / 10, 1.0),
                "all_scores": framework_scores
            }
            
        except Exception as e:
            logging.error(f" Erreur détection structure: {e}")
            return {"framework": "unknown", "confidence": 0}
    
    def detect_build_tools(self, project_path: str) -> List[str]:
        """
        Détecte les outils de build utilisés
        """
        build_tools = []
        
        try:
            package_json_path = os.path.join(project_path, 'package.json')
            if os.path.exists(package_json_path):
                with open(package_json_path, 'r', encoding='utf-8') as f:
                    package_data = json.load(f)
                
                scripts = package_data.get('scripts', {})
                dependencies = {**package_data.get('dependencies', {}), 
                              **package_data.get('devDependencies', {})}
                
                # Détection webpack
                if any('webpack' in key for key in dependencies.keys()):
                    build_tools.append('webpack')
                
                # Détection vite
                if any('vite' in key for key in dependencies.keys()):
                    build_tools.append('vite')
                
                # Détection des scripts de build
                if 'build' in scripts:
                    build_script = scripts['build'].lower()
                    if 'webpack' in build_script:
                        build_tools.append('webpack')
                    elif 'vite' in build_script:
                        build_tools.append('vite')
                    elif 'next' in build_script:
                        build_tools.append('next_build')
            
            # Détection via fichiers de configuration
            config_files = ['webpack.config.js', 'vite.config.js', 'next.config.js']
            for config_file in config_files:
                if os.path.exists(os.path.join(project_path, config_file)):
                    build_tools.append(config_file.replace('.config.js', ''))
            
        except Exception as e:
            logging.error(f" Erreur détection build tools: {e}")
        
        return list(set(build_tools))
    
    def detect_state_management(self, project_path: str) -> List[str]:
        """
        Détecte les solutions de state management
        """
        state_managers = []
        
        try:
            package_json_path = os.path.join(project_path, 'package.json')
            if os.path.exists(package_json_path):
                with open(package_json_path, 'r', encoding='utf-8') as f:
                    package_data = json.load(f)
                
                dependencies = {**package_data.get('dependencies', {}), 
                              **package_data.get('devDependencies', {})}
                
                state_libraries = {
                    'redux': ['redux', '@reduxjs/toolkit'],
                    'mobx': ['mobx'],
                    'vuex': ['vuex'],
                    'pinia': ['pinia'],
                    'zustand': ['zustand'],
                    'recoil': ['recoil']
                }
                
                for manager, libs in state_libraries.items():
                    if any(lib in dependencies for lib in libs):
                        state_managers.append(manager)
            
        except Exception as e:
            logging.error(f" Erreur détection state management: {e}")
        
        return state_managers
    
    def get_framework_config(self, framework: str) -> Dict:
        """
        Retourne la configuration type pour un framework
        """
        configs = {
            'react': {
                'entry_point': 'src/index.js',
                'components_dir': 'src/components',
                'routing': 'react-router-dom',
                'styling': ['css', 'styled-components', 'tailwind']
            },
            'vue': {
                'entry_point': 'src/main.js',
                'components_dir': 'src/components',
                'routing': 'vue-router',
                'styling': ['css', 'scss', 'tailwind']
            },
            'angular': {
                'entry_point': 'src/main.ts',
                'components_dir': 'src/app',
                'routing': '@angular/router',
                'styling': ['css', 'scss', 'angular-material']
            },
            'nextjs': {
                'entry_point': 'pages/_app.js',
                'components_dir': 'components',
                'routing': 'file_system',
                'styling': ['css', 'styled-jsx', 'tailwind']
            }
        }
        
        return configs.get(framework, {})
    
    def _analyze_dependencies(self, dependencies: Dict) -> Dict:
        """Analyse les dépendances pour détecter le framework"""
        framework_scores = {framework: 0 for framework in self.framework_indicators.keys()}
        
        for dep_name in dependencies.keys():
            for framework, indicators in self.framework_indicators.items():
                for indicator in indicators:
                    if indicator in dep_name.lower():
                        framework_scores[framework] += 1
        
        best_framework = max(framework_scores.items(), key=lambda x: x[1])
        
        return {
            "framework": best_framework[0] if best_framework[1] > 0 else "unknown",
            "confidence": min(best_framework[1] / 5, 1.0),
            "dependencies_analysis": framework_scores
        }