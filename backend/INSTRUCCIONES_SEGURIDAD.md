# 🔒 GUÍA COMPLETA DE SEGURIDAD

## 📋 REQUISITOS IMPLEMENTADOS

### ✅ Requisito 9: Análisis de Vulnerabilidades
- Safety para dependencias Python
- Bandit para análisis de código
- Snyk (opcional) para vulnerabilidades
- SonarQube para calidad de código
- Reporte en Word generado automáticamente

### ✅ Requisito 10: Autenticación y Control de Acceso
- Sistema de autenticación JWT
- 3 roles de usuario (Admin, User, Viewer)
- Control de permisos por endpoint
- Hashing de contraseñas con bcrypt

### ✅ Requisito 11: Protección de Datos Sensibles
- Encriptación AES para datos personales
- Variables de entorno para credenciales
- Claves de encriptación seguras
- Datos personales (email, teléfono, dirección) encriptados en BD

---

## 🚀 INSTALACIÓN

### Paso 1: Instalar dependencias
```powershell
pip install -r backend/requirements.txt
```

### Paso 2: Instalar herramientas de seguridad
```powershell
.\install_security.ps1
```

### Paso 3: Configurar variables de entorno
```powershell
# Copiar .env.example a .env
Copy-Item .env.example .env

# Editar .env y cambiar las claves secretas
notepad .env
```

---

## 🔐 USO DEL SISTEMA DE AUTENTICACIÓN

### Registrar usuario
```powershell
$body = @{
    username = "juan"
    email = "juan@example.com"
    password = "Password123"
    full_name = "Juan Pérez"
    phone = "555-1234"
    address = "Calle Falsa 123"
} | ConvertTo-Json

Invoke-WebRequest -Uri http://localhost:8000/register -Method POST -Body $body -ContentType "application/json"
```

### Login y obtener token
```powershell
$body = "username=juan&password=Password123"
$response = Invoke-WebRequest -Uri http://localhost:8000/token -Method POST -Body $body -ContentType "application/x-www-form-urlencoded"
$token = ($response.Content | ConvertFrom-Json).access_token
```

### Usar token en requests
```powershell
$headers = @{
    "Authorization" = "Bearer $token"
}

Invoke-WebRequest -Uri http://localhost:8000/analyze -Method POST -Headers $headers -Body $analysisBody -ContentType "application/json"
```

---

## 🔍 ANÁLISIS DE SEGURIDAD

### Ejecutar análisis completo
```powershell
python security_scan.py
```

### Generar reporte en Word
```powershell
python generar_reporte_word.py
```

### Ver reportes generados
```powershell
dir security_reports\
```

---

## 👥 ROLES Y PERMISOS

| Rol | Permisos |
|-----|----------|
| **Admin** | Todos (crear, eliminar, ver, gestionar usuarios) |
| **User** | Crear paletas, eliminar propias, ver paletas |
| **Viewer** | Solo ver paletas y estadísticas |

---

## 📊 DEMOSTRACIÓN

### 1. Mostrar autenticación
```powershell
# Intentar sin autenticación (debe fallar)
Invoke-WebRequest -Uri http://localhost:8000/analyze -Method POST

# Con autenticación (debe funcionar)
Invoke-WebRequest -Uri http://localhost:8000/analyze -Method POST -Headers $headers
```

### 2. Mostrar encriptación
```powershell
# Ver datos en BD (están encriptados)
sqlite3 data/palettes.db "SELECT phone, address FROM users;"
```

### 3. Mostrar análisis de vulnerabilidades
```powershell
# Ver reporte
notepad security_reports\Analisis_Vulnerabilidades_Emotion_Color.docx
```

---

## 🎓 PARA LA ENTREGA

1. **Documento Word**: `security_reports/Analisis_Vulnerabilidades_Emotion_Color.docx`
2. **Demostrar autenticación**: Login + Request autenticado
3. **Demostrar encriptación**: Mostrar datos encriptados en BD
4. **Mostrar análisis**: Ejecutar security_scan.py en vivo