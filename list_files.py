#!/usr/bin/env python3
"""
Script pour lister les fichiers générés par KAIN 1.0
"""

import os
import json
from pathlib import Path

def list_generated_files():
    """Liste tous les fichiers générés"""
    base_dirs = ["./generated_databases", "./generated_projects"]
    
    print(" FICHIERS GÉNÉRÉS PAR KAIN 1.0")
    print("=" * 50)
    
    for base_dir in base_dirs:
        if os.path.exists(base_dir):
            print(f"\n {base_dir}:")
            print("-" * 30)
            
            for project_dir in os.listdir(base_dir):
                project_path = os.path.join(base_dir, project_dir)
                if os.path.isdir(project_path):
                    print(f"\n    Projet: {project_dir}")
                    for root, dirs, files in os.walk(project_path):
                        level = root.replace(project_path, '').count(os.sep)
                        indent = ' ' * 2 * level
                        print(f'{indent} {os.path.basename(root)}/')
                        subindent = ' ' * 2 * (level + 1)
                        for file in files:
                            file_path = os.path.join(root, file)
                            file_size = os.path.getsize(file_path)
                            print(f'{subindent} {file} ({file_size} bytes)')

if __name__ == '__main__':
    list_generated_files()