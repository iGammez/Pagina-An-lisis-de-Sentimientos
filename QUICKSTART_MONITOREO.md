# 🚀 GUÍA DE INICIO RÁPIDO - SISTEMA DE MONITOREO

## Paso 1: Verificar estructura de carpetas
```bash
python setup_monitoring.py
```

## Paso 2: Instalar dependencias
```bash
cd backend
pip install -r requirements.txt
cd ..
```

## Paso 3: Iniciar servicios
```bash
docker-compose -f docker-compose-monitoring.yml up -d
```

## Paso 4: Verificar instalación
```bash
python verificar_monitoreo.py
```

## Paso 5: Acceder a Grafana
1. Abre http://localhost:3000
2. Usuario: `admin`
3. Password: `admin123`

## Paso 6: Generar datos de prueba
```bash
python test_rendimiento.py
```

## 📊 Servicios Disponibles

- **API Backend**: http://localhost:8000
- **Métricas**: http://localhost:8000/metrics
- **Grafana**: http://localhost:3000 (admin/admin123)
- **Prometheus**: http://localhost:9091
- **AlertManager**: http://localhost:9093

## 🔧 Comandos Útiles
```bash
# Ver logs en tiempo real
docker-compose -f docker-compose-monitoring.yml logs -f backend

# Reiniciar servicios
docker-compose -f docker-compose-monitoring.yml restart

# Detener todo
docker-compose -f docker-compose-monitoring.yml down

# Ver estado
docker-compose -f docker-compose-monitoring.yml ps
```

## 🆘 Problemas Comunes

### Los servicios no inician
```bash
docker-compose -f docker-compose-monitoring.yml down
docker-compose -f docker-compose-monitoring.yml up -d
```

### No aparecen métricas
1. Verifica: http://localhost:9091/targets
2. Verifica: http://localhost:8000/metrics
3. Espera 1-2 minutos

### Grafana no carga dashboard
1. Verifica que los archivos estén en `monitoring/grafana/`
2. Reinicia Grafana: `docker-compose -f docker-compose-monitoring.yml restart grafana`