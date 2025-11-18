# Script de instalación de herramientas de seguridad
Write-Host "🔒 INSTALANDO HERRAMIENTAS DE SEGURIDAD" -ForegroundColor Cyan
Write-Host "=" * 70

# Instalar dependencias Python de seguridad
Write-Host "`n📦 Instalando dependencias de seguridad..." -ForegroundColor Yellow
pip install safety bandit python-docx cryptography python-jose passlib bcrypt

# Verificar instalación
Write-Host "`n✅ Verificando instalaciones..." -ForegroundColor Yellow

$tools = @("safety", "bandit")
foreach ($tool in $tools) {
    try {
        & $tool --version | Out-Null
        Write-Host "$tool instalado correctamente" -ForegroundColor Green
    } catch {
        Write-Host "Error con $tool" -ForegroundColor Red
    }
}

# Instrucciones para Snyk (opcional)
Write-Host "`n📝 INSTRUCCIONES ADICIONALES:" -ForegroundColor Cyan
Write-Host "Para instalar Snyk (opcional):"
Write-Host "  1. Instala Node.js desde https://nodejs.org"
Write-Host "  2. Ejecuta: npm install -g snyk"
Write-Host "  3. Ejecuta: snyk auth"

# Instrucciones para SonarQube
Write-Host "`nPara usar SonarQube:"
Write-Host "  1. Ejecuta: docker-compose -f docker-compose-security.yml up -d sonarqube"
Write-Host "  2. Abre: http://localhost:9000"
Write-Host "  3. Login: admin/admin"
Write-Host "  4. Genera un token en: My Account > Security > Generate Token"
Write-Host "  5. Ejecuta análisis con sonar-scanner"

Write-Host "`nInstalación completada" -ForegroundColor Green
Write-Host "`n💡 Próximos pasos:"
Write-Host "  1. python security_scan.py"
Write-Host "  2. python generar_reporte_word.py"
Write-Host "  3. Revisar: security_reports/Analisis_Vulnerabilidades_Emotion_Color.docx"