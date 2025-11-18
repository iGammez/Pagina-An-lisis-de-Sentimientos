#!/usr/bin/env python3
"""
Script de configuración del sistema de monitoreo
Crea estructura de carpetas necesarias
"""

import os
from pathlib import Path

print("CONFIGURANDO SISTEMA DE MONITOREO")
print("=" * 60)
print()

# Crear estructura de directorios
directories = [
    "logs",
    "monitoring",
    "monitoring/grafana",
    "monitoring/grafana/provisioning",
    "monitoring/grafana/provisioning/datasources",
    "monitoring/grafana/provisioning/dashboards",
    "monitoring/grafana/dashboards",
]

for directory in directories:
    Path(directory).mkdir(parents=True, exist_ok=True)
    print(f"✅ Directorio creado: {directory}")

print()
print("=" * 60)
print("ESTRUCTURA DE CARPETAS CREADA")
print("=" * 60)
print()
print("PRÓXIMOS PASOS:")
print()
print("1. Copia todos los archivos que te proporcioné a sus ubicaciones")
print("2. Actualiza backend/requirements.txt")
print("3. Ejecuta: pip install -r backend/requirements.txt")
print("4. Ejecuta: docker-compose -f docker-compose-monitoring.yml up -d")
print("5. Verifica: python verificar_monitoreo.py")
print()