"""
Concepteur IA de bases de données KAIN 1.0
Conçoit les schémas de base de données adaptés
"""

import logging
from typing import Dict, List, Any

class AIDatabaseDesigner:
    """
    Utilise l'IA pour concevoir des schémas de base de données optimisés
    """
    
    def __init__(self):
        self.supported_databases = ['postgresql', 'mysql', 'mongodb', 'sqlite']
        logging.info(" Concepteur IA base de données initialisé")
    
    def design_database(self, frontend_analysis: Dict, backend_type: str = 'auto') -> Dict:
        """
        Conçoit un schéma de base de données basé sur l'analyse frontend
        """
        try:
            logging.info(" Conception du schéma de base de données...")
            
            data_models = frontend_analysis.get('data_models', [])
            features = frontend_analysis.get('features', [])
            
            # Détermine le type de base de données
            db_type = self._determine_database_type(frontend_analysis, backend_type)
            
            # Génère le schéma
            schema = self._generate_schema(data_models, db_type, features)
            
            # Génère les migrations
            migrations = self._generate_migrations(schema, db_type)
            
            # Génère les seeders
            seeders = self._generate_seeders(schema, db_type)
            
            return {
                "database_type": db_type,
                "schema": schema,
                "migrations": migrations,
                "seeders": seeders,
                "optimization_recommendations": self._generate_optimization_recommendations(schema, db_type)
            }
            
        except Exception as e:
            logging.error(f"❌ Erreur conception base de données: {e}")
            return self._get_default_design()
    
    def _determine_database_type(self, frontend_analysis: Dict, backend_type: str) -> str:
        """Détermine le type de base de données optimal"""
        data_models = frontend_analysis.get('data_models', [])
        features = frontend_analysis.get('features', [])
        
        # Règles de décision
        if any('real_time' in feature for feature in features):
            return 'mongodb'
        
        if len(data_models) > 10:
            return 'postgresql'
        
        if any(model.get('relationships') for model in data_models):
            return 'mysql'
        
        return 'postgresql'  # Par défaut
    
    def _generate_schema(self, data_models: List[Dict], db_type: str, features: List[str]) -> Dict:
        """Génère le schéma de base de données"""
        tables = []
        
        for model in data_models:
            table = self._convert_model_to_table(model, db_type, features)
            tables.append(table)
        
        # Ajoute les tables système si nécessaire
        if any('auth' in feature for feature in features):
            tables.append(self._generate_auth_table(db_type))
        
        if any('file' in feature for feature in features):
            tables.append(self._generate_file_storage_table(db_type))
        
        return {
            "database_type": db_type,
            "tables": tables,
            "relationships": self._identify_relationships(tables),
            "indexes": self._generate_indexes(tables, db_type),
            "constraints": self._generate_constraints(tables, db_type)
        }
    
    def _convert_model_to_table(self, model: Dict, db_type: str, features: List[str]) -> Dict:
        """Convertit un modèle de données en table de base de données"""
        model_name = model.get('name', 'Unknown')
        fields = model.get('fields', [])
        
        table = {
            "name": model_name.lower() + 's',
            "description": f"Table for {model_name} entities",
            "columns": [],
            "primary_key": "id"
        }
        
        # Ajoute l'ID par défaut
        table["columns"].append({
            "name": "id",
            "type": self._map_field_type("id", db_type),
            "constraints": ["PRIMARY KEY", "AUTO_INCREMENT"] if db_type != 'mongodb' else [],
            "nullable": False
        })
        
        # Convertit les champs en colonnes
        for field in fields:
            column = {
                "name": field.lower(),
                "type": self._map_field_type(field, db_type),
                "constraints": self._generate_field_constraints(field, db_type),
                "nullable": "id" not in field.lower()
            }
            table["columns"].append(column)
        
        # Ajoute les timestamps si nécessaire
        if any('audit' in feature for feature in features):
            table["columns"].extend([
                {
                    "name": "created_at",
                    "type": "TIMESTAMP" if db_type in ['postgresql', 'mysql'] else "DATETIME",
                    "constraints": ["DEFAULT CURRENT_TIMESTAMP"],
                    "nullable": False
                },
                {
                    "name": "updated_at", 
                    "type": "TIMESTAMP" if db_type in ['postgresql', 'mysql'] else "DATETIME",
                    "constraints": ["DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP"],
                    "nullable": False
                }
            ])
        
        return table
    
    def _map_field_type(self, field_name: str, db_type: str) -> str:
        """Mappe les noms de champs vers les types de base de données"""
        field_lower = field_name.lower()
        
        type_mappings = {
            'postgresql': {
                'id': 'SERIAL',
                'name': 'VARCHAR(255)',
                'email': 'VARCHAR(255)',
                'password': 'VARCHAR(255)',
                'description': 'TEXT',
                'price': 'DECIMAL(10,2)',
                'quantity': 'INTEGER',
                'created': 'TIMESTAMP',
                'updated': 'TIMESTAMP',
                'default': 'VARCHAR(255)'
            },
            'mysql': {
                'id': 'INT AUTO_INCREMENT',
                'name': 'VARCHAR(255)',
                'email': 'VARCHAR(255)',
                'password': 'VARCHAR(255)',
                'description': 'TEXT',
                'price': 'DECIMAL(10,2)',
                'quantity': 'INT',
                'created': 'TIMESTAMP',
                'updated': 'TIMESTAMP',
                'default': 'VARCHAR(255)'
            },
            'mongodb': {
                'default': 'string'
            }
        }
        
        db_mapping = type_mappings.get(db_type, type_mappings['postgresql'])
        
        for key, value in db_mapping.items():
            if key in field_lower:
                return value
        
        return db_mapping['default']
    
    def _generate_field_constraints(self, field_name: str, db_type: str) -> List[str]:
        """Génère les contraintes pour un champ"""
        constraints = []
        field_lower = field_name.lower()
        
        if 'email' in field_lower:
            constraints.append('UNIQUE')
        
        if 'password' in field_lower:
            constraints.append('HASHED')  # Pour MongoDB
        
        return constraints
    
    def _identify_relationships(self, tables: List[Dict]) -> List[Dict]:
        """Identifie les relations entre les tables"""
        relationships = []
        
        for i, table in enumerate(tables):
            for j, other_table in enumerate(tables):
                if i != j:
                    # Relation simple basée sur les noms
                    if table['name'] in other_table['name'] or other_table['name'] in table['name']:
                        relationships.append({
                            "from_table": table['name'],
                            "to_table": other_table['name'],
                            "type": "ONE_TO_MANY",
                            "foreign_key": f"{other_table['name'].rstrip('s')}_id"
                        })
        
        return relationships
    
    def _generate_indexes(self, tables: List[Dict], db_type: str) -> List[Dict]:
        """Génère les index pour optimiser les performances"""
        indexes = []
        
        for table in tables:
            # Index sur les champs communs
            for column in table['columns']:
                if any(keyword in column['name'] for keyword in ['email', 'name', 'created']):
                    indexes.append({
                        "table": table['name'],
                        "column": column['name'],
                        "type": "BTREE" if db_type != 'mongodb' else "ASCENDING",
                        "unique": 'email' in column['name']
                    })
        
        return indexes
    
    def _generate_constraints(self, tables: List[Dict], db_type: str) -> List[Dict]:
        """Génère les contraintes de base de données"""
        constraints = []
        
        for table in tables:
            for column in table['columns']:
                if not column.get('nullable', True):
                    constraints.append({
                        "table": table['name'],
                        "column": column['name'],
                        "type": "NOT NULL"
                    })
        
        return constraints
    
    def _generate_migrations(self, schema: Dict, db_type: str) -> List[str]:
        """Génère les scripts de migration"""
        migrations = []
        
        # Migration initiale
        initial_migration = self._create_initial_migration(schema, db_type)
        migrations.append(initial_migration)
        
        # Ajoute des migrations pour les indexes
        for index in schema.get('indexes', []):
            migration = self._create_index_migration(index, db_type)
            migrations.append(migration)
        
        return migrations
    
    def _generate_seeders(self, schema: Dict, db_type: str) -> List[Dict]:
        """Génère les données de test"""
        seeders = []
        
        for table in schema.get('tables', []):
            seeder = {
                "table": table['name'],
                "data": self._generate_sample_data(table, db_type)
            }
            seeders.append(seeder)
        
        return seeders
    
    def _generate_optimization_recommendations(self, schema: Dict, db_type: str) -> List[str]:
        """Génère des recommandations d'optimisation"""
        recommendations = []
        
        table_count = len(schema.get('tables', []))
        if table_count > 20:
            recommendations.append("Envisagez la normalisation de la base de données")
        
        if any(len(table.get('columns', [])) > 30 for table in schema.get('tables', [])):
            recommendations.append("Certaines tables ont beaucoup de colonnes - envisagez le vertical partitioning")
        
        if db_type == 'mongodb':
            recommendations.append("Configurez les index appropriés pour les requêtes fréquentes")
        else:
            recommendations.append("Mettez en place la réplication pour la haute disponibilité")
        
        return recommendations
    
    def _generate_auth_table(self, db_type: str) -> Dict:
        """Génère la table d'authentification"""
        return {
            "name": "users",
            "description": "User authentication table",
            "columns": [
                {
                    "name": "id",
                    "type": self._map_field_type("id", db_type),
                    "constraints": ["PRIMARY KEY", "AUTO_INCREMENT"] if db_type != 'mongodb' else [],
                    "nullable": False
                },
                {
                    "name": "email",
                    "type": self._map_field_type("email", db_type),
                    "constraints": ["UNIQUE", "NOT NULL"],
                    "nullable": False
                },
                {
                    "name": "password_hash",
                    "type": "VARCHAR(255)",
                    "constraints": ["NOT NULL"],
                    "nullable": False
                },
                {
                    "name": "created_at",
                    "type": "TIMESTAMP",
                    "constraints": ["DEFAULT CURRENT_TIMESTAMP"],
                    "nullable": False
                }
            ],
            "primary_key": "id"
        }
    
    def _generate_file_storage_table(self, db_type: str) -> Dict:
        """Génère la table de stockage de fichiers"""
        return {
            "name": "files",
            "description": "File storage table",
            "columns": [
                {
                    "name": "id",
                    "type": self._map_field_type("id", db_type),
                    "constraints": ["PRIMARY KEY", "AUTO_INCREMENT"] if db_type != 'mongodb' else [],
                    "nullable": False
                },
                {
                    "name": "filename",
                    "type": "VARCHAR(255)",
                    "constraints": ["NOT NULL"],
                    "nullable": False
                },
                {
                    "name": "mime_type",
                    "type": "VARCHAR(100)",
                    "constraints": [],
                    "nullable": False
                },
                {
                    "name": "size",
                    "type": "BIGINT",
                    "constraints": [],
                    "nullable": False
                },
                {
                    "name": "created_at",
                    "type": "TIMESTAMP",
                    "constraints": ["DEFAULT CURRENT_TIMESTAMP"],
                    "nullable": False
                }
            ],
            "primary_key": "id"
        }
    
    def _create_initial_migration(self, schema: Dict, db_type: str) -> str:
        """Crée la migration initiale"""
        if db_type == 'mongodb':
            return "// MongoDB schema will be enforced at application level"
        
        migration = ["-- Initial migration", "BEGIN;"]
        
        for table in schema.get('tables', []):
            create_table = self._generate_create_table_sql(table, db_type)
            migration.append(create_table)
        
        migration.append("COMMIT;")
        return "\n".join(migration)
    
    def _generate_create_table_sql(self, table: Dict, db_type: str) -> str:
        """Génère le SQL CREATE TABLE"""
        columns = []
        
        for column in table.get('columns', []):
            col_def = f"  {column['name']} {column['type']}"
            
            for constraint in column.get('constraints', []):
                col_def += f" {constraint}"
            
            if not column.get('nullable', True):
                col_def += " NOT NULL"
            
            columns.append(col_def)
        
        columns_sql = ",\n".join(columns)
        return f"CREATE TABLE {table['name']} (\n{columns_sql}\n);"
    
    def _create_index_migration(self, index: Dict, db_type: str) -> str:
        """Crée une migration d'index"""
        unique = "UNIQUE " if index.get('unique') else ""
        return f"CREATE {unique}INDEX idx_{index['table']}_{index['column']} ON {index['table']} ({index['column']});"
    
    def _generate_sample_data(self, table: Dict, db_type: str) -> List[Dict]:
        """Génère des données d'exemple"""
        sample_data = []
        
        # Génère 3 entrées d'exemple par table
        for i in range(1, 4):
            entry = {}
            for column in table.get('columns', []):
                entry[column['name']] = self._generate_sample_value(column, i)
            sample_data.append(entry)
        
        return sample_data
    
    def _generate_sample_value(self, column: Dict, index: int):
        """Génère une valeur d'exemple pour une colonne"""
        col_name = column['name'].lower()
        col_type = column['type'].lower()
        
        if 'id' in col_name and col_name != 'id':
            return index
        
        if 'email' in col_name:
            return f"user{index}@example.com"
        
        if 'name' in col_name:
            return f"Sample {col_name.capitalize()} {index}"
        
        if 'price' in col_name:
            return round(index * 10.5, 2)
        
        if 'created' in col_name or 'updated' in col_name:
            return "2024-01-01 00:00:00"
        
        return f"sample_value_{index}"
    
    def _get_default_design(self) -> Dict:
        """Retourne un schéma par défaut en cas d'erreur"""
        return {
            "database_type": "postgresql",
            "schema": {
                "tables": [],
                "relationships": [],
                "indexes": [],
                "constraints": []
            },
            "migrations": [],
            "seeders": [],
            "optimization_recommendations": []
        }