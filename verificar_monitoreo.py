#!/usr/bin/env python3
"""
Script de verificación del sistema de monitoreo
"""

import requests
import time
import sys

print(" VERIFICANDO SISTEMA DE MONITOREO")
print("=" * 60)

services = {
    "API Backend": "http://localhost:8000/health",
    "Métricas Prometheus": "http://localhost:8000/metrics",
    "Prometheus": "http://localhost:9091/-/healthy",
    "Grafana": "http://localhost:3000/api/health",
    "AlertManager": "http://localhost:9093/-/healthy",
}

all_ok = True

for service_name, url in services.items():
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            print(f" {service_name}: OK")
        else:
            print(f"{service_name}: Respondió con código {response.status_code}")
            all_ok = False
    except requests.exceptions.ConnectionError:
        print(f"❌ {service_name}: No se puede conectar")
        all_ok = False
    except Exception as e:
        print(f" {service_name}: Error - {e}")
        all_ok = False
    
    time.sleep(0.5)

print("\n" + "=" * 60)

if all_ok:
    print("TODOS LOS SERVICIOS ESTÁN FUNCIONANDO CORRECTAMENTE")
    sys.exit(0)
else:
    print(" ALGUNOS SERVICIOS NO ESTÁN DISPONIBLES")
    print("\nSugerencias:")
    print("1. Ejecuta: docker-compose -f docker-compose-monitoring.yml up -d")
    print("2. Espera 30 segundos y vuelve a verificar")
    print("3. Revisa logs: docker-compose -f docker-compose-monitoring.yml logs")
    sys.exit(1)