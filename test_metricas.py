#!/usr/bin/env python3
"""
Script de prueba del sistema de métricas
"""

import sys
sys.path.insert(0, 'backend')

from metrics import (
    record_palette_created, record_palette_deleted,
    record_api_request, update_system_metrics,
    metrics_exporter
)
import time

print("PROBANDO SISTEMA DE MÉTRICAS\n")

# Iniciar servidor de métricas
print("Iniciando servidor de métricas en puerto 9090...")
metrics_exporter.start_server()

# Generar métricas de prueba
print("\n Generando métricas de prueba...\n")

for i in range(20):
    sentiment = "positive" if i % 2 == 0 else "negative"
    method = ["hybrid", "vader", "textblob"][i % 3]
    
    record_palette_created(
        sentiment_type=sentiment,
        method=method,
        polarity=0.5 if sentiment == "positive" else -0.5,
        confidence=0.8
    )
    
    record_api_request("/analyze", "POST", 200)
    
    if i % 5 == 0:
        record_palette_deleted("manual")
    
    time.sleep(0.1)

# Actualizar métricas del sistema
update_system_metrics()

print(" Métricas generadas exitosamente")
print("\n Accede a las métricas en:")
print("   http://localhost:9090/metrics")
print("\nPresiona Ctrl+C para detener el servidor...")

try:
    while True:
        time.sleep(10)
        update_system_metrics()
except KeyboardInterrupt:
    print("\n\nServidor detenido")