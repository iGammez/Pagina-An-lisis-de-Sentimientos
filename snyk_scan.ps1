# Script de análisis de seguridad con Snyk
Write-Host " ANÁLISIS DE SEGURIDAD CON SNYK" -ForegroundColor Cyan
Write-Host "=" * 70

# Verificar si Snyk está instalado
if (-not (Get-Command snyk -ErrorAction SilentlyContinue)) {
    Write-Host " Snyk no está instalado" -ForegroundColor Red
    Write-Host "Instala Snyk con: npm install -g snyk" -ForegroundColor Yellow
    Write-Host "O visita: https://snyk.io/docs/cli/" -ForegroundColor Yellow
    exit 1
}

# Crear directorio de reportes
New-Item -ItemType Directory -Force -Path "security_reports" | Out-Null

$timestamp = Get-Date -Format "yyyyMMdd_HHmmss"
$reportFile = "security_reports/snyk_report_$timestamp.txt"

Write-Host "` Analizando dependencias..." -ForegroundColor Yellow

# Análisis de dependencias
snyk test --file=backend/requirements.txt --json > "security_reports/snyk_temp.json"

# Leer resultados
if (Test-Path "security_reports/snyk_temp.json") {
    $snykData = Get-Content "security_reports/snyk_temp.json" | ConvertFrom-Json
    
    $vulnCount = ($snykData.vulnerabilities).Count
    
    Write-Host "Análisis completado: $vulnCount vulnerabilidades encontradas" -ForegroundColor Green
    
    # Generar reporte legible
    @"
================================
REPORTE DE SNYK
================================
Fecha: $(Get-Date -Format "yyyy-MM-dd HH:mm:ss")
Proyecto: Análisis Emocional a Color
Total vulnerabilidades: $vulnCount

DETALLES:
"@ | Out-File $reportFile
    
    foreach ($vuln in $snykData.vulnerabilities) {
        @"

Paquete: $($vuln.packageName)
Versión: $($vuln.version)
Severidad: $($vuln.severity)
Título: $($vuln.title)
Descripción: $($vuln.description)
Recomendación: $($vuln.fixedIn -join ", ")
---
"@ | Out-File $reportFile -Append
    }
    
    Write-Host "` Reporte generado: $reportFile" -ForegroundColor Cyan
}

Write-Host "`Análisis completado" -ForegroundColor Green