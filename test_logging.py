#!/usr/bin/env python3
"""
Script de prueba del sistema de logging
"""

import sys
sys.path.insert(0, 'backend')

from logger_config import app_logger, event_logger
import time

print(" PROBANDO SISTEMA DE LOGGING\n")

# Probar diferentes niveles
app_logger.debug("Mensaje de DEBUG")
app_logger.info("Mensaje de INFO")
app_logger.warning(" Mensaje de WARNING")
app_logger.error(" Mensaje de ERROR")

# Probar eventos específicos
print("\n📝 Probando eventos específicos...")

event_logger.log_palette_created(
    text="Texto de prueba",
    sentiment="positive",
    colors=["#ff0000", "#00ff00", "#0000ff"],
    method="hybrid",
    confidence=0.85,
    execution_time=0.234
)

event_logger.log_api_call(
    endpoint="/analyze",
    method="POST",
    status_code=200,
    execution_time=0.456,
    client_ip="127.0.0.1"
)

event_logger.log_palette_deleted(palette_id=123, user_action=True)

# Probar error con contexto
try:
    raise ValueError("Error de prueba")
except Exception as e:
    event_logger.log_error(
        error_type="test_error",
        error_message=str(e),
        context={"test": True}
    )

print("\nLogs generados exitosamente")
print("\n Revisa los archivos en la carpeta 'logs/':")
print("   - logs/app.log (texto legible)")
print("   - logs/app_structured.json (JSON estructurado)")
print("   - logs/errors.log (solo errores)")