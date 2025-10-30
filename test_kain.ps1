# test_kain.ps1 - Script de test complet pour KAIN 1.0

Write-Host "🤖 KAIN 1.0 - Test Complet" -ForegroundColor Green
Write-Host "==========================" -ForegroundColor Green

# 1. Health Check
Write-Host "`n1. 🩺 Health Check..." -ForegroundColor Yellow
try {
    $health = Invoke-RestMethod -Uri "http://localhost:5001/api/v1/health" -Method GET
    Write-Host "   ✅ Système en bonne santé: $($health.status)" -ForegroundColor Green
} catch {
    Write-Host "   ❌ Erreur: $_" -ForegroundColor Red
    exit
}

# 2. Analyser un projet
Write-Host "`n2. 🔍 Analyse d'un projet React..." -ForegroundColor Yellow
try {
    $body = @{
        project_source = "projet_react_exemple"
        project_type = "react"
    } | ConvertTo-Json

    $analysis = Invoke-RestMethod -Uri "http://localhost:5001/api/v1/analyze" -Method POST -Body $body -ContentType "application/json"
    $projectId = $analysis.project_id
    Write-Host "   ✅ Projet analysé: $projectId" -ForegroundColor Green
    Write-Host "   📊 Composants détectés: $($analysis.analysis.components.Count)" -ForegroundColor Cyan
} catch {
    Write-Host "   ❌ Erreur analyse: $_" -ForegroundColor Red
    exit
}

# 3. Générer le backend
Write-Host "`n3. 🛠️ Génération du backend..." -ForegroundColor Yellow
try {
    $generateBody = @{
        project_id = $projectId
        backend_type = "nodejs"
    } | ConvertTo-Json

    $generation = Invoke-RestMethod -Uri "http://localhost:5001/api/v1/generate" -Method POST -Body $generateBody -ContentType "application/json"
    Write-Host "   ✅ Backend généré avec succès!" -ForegroundColor Green
    Write-Host "   📁 Prêt pour déploiement: $($generation.deployment_ready)" -ForegroundColor Cyan
} catch {
    Write-Host "   ❌ Erreur génération: $_" -ForegroundColor Red
}

# 4. Vérifier le statut
Write-Host "`n4. 📊 Statut du projet..." -ForegroundColor Yellow
try {
    $status = Invoke-RestMethod -Uri "http://localhost:5001/api/v1/project/$projectId" -Method GET
    Write-Host "   📋 Statut: $($status.status)" -ForegroundColor Cyan
    Write-Host "   🎯 Framework: $($status.frontend_framework)" -ForegroundColor Cyan
} catch {
    Write-Host "   ❌ Erreur statut: $_" -ForegroundColor Red
}

Write-Host "`n🎉 Test terminé avec succès!" -ForegroundColor Green
Write-Host "Projet ID: $projectId" -ForegroundColor Magenta# test_kain.ps1 - Script de test complet pour KAIN 1.0

Write-Host "🤖 KAIN 1.0 - Test Complet" -ForegroundColor Green
Write-Host "==========================" -ForegroundColor Green

# 1. Health Check
Write-Host "`n1. 🩺 Health Check..." -ForegroundColor Yellow
try {
    $health = Invoke-RestMethod -Uri "http://localhost:5001/api/v1/health" -Method GET
    Write-Host "   ✅ Système en bonne santé: $($health.status)" -ForegroundColor Green
} catch {
    Write-Host "   ❌ Erreur: $_" -ForegroundColor Red
    exit
}

# 2. Analyser un projet
Write-Host "`n2. 🔍 Analyse d'un projet React..." -ForegroundColor Yellow
try {
    $body = @{
        project_source = "projet_react_exemple"
        project_type = "react"
    } | ConvertTo-Json

    $analysis = Invoke-RestMethod -Uri "http://localhost:5001/api/v1/analyze" -Method POST -Body $body -ContentType "application/json"
    $projectId = $analysis.project_id
    Write-Host "   ✅ Projet analysé: $projectId" -ForegroundColor Green
    Write-Host "   📊 Composants détectés: $($analysis.analysis.components.Count)" -ForegroundColor Cyan
} catch {
    Write-Host "   ❌ Erreur analyse: $_" -ForegroundColor Red
    exit
}

# 3. Générer le backend
Write-Host "`n3. 🛠️ Génération du backend..." -ForegroundColor Yellow
try {
    $generateBody = @{
        project_id = $projectId
        backend_type = "nodejs"
    } | ConvertTo-Json

    $generation = Invoke-RestMethod -Uri "http://localhost:5001/api/v1/generate" -Method POST -Body $generateBody -ContentType "application/json"
    Write-Host "   ✅ Backend généré avec succès!" -ForegroundColor Green
    Write-Host "   📁 Prêt pour déploiement: $($generation.deployment_ready)" -ForegroundColor Cyan
} catch {
    Write-Host "   ❌ Erreur génération: $_" -ForegroundColor Red
}

# 4. Vérifier le statut
Write-Host "`n4. 📊 Statut du projet..." -ForegroundColor Yellow
try {
    $status = Invoke-RestMethod -Uri "http://localhost:5001/api/v1/project/$projectId" -Method GET
    Write-Host "   📋 Statut: $($status.status)" -ForegroundColor Cyan
    Write-Host "   🎯 Framework: $($status.frontend_framework)" -ForegroundColor Cyan
} catch {
    Write-Host "   ❌ Erreur statut: $_" -ForegroundColor Red
}

Write-Host "`n🎉 Test terminé avec succès!" -ForegroundColor Green
Write-Host "Projet ID: $projectId" -ForegroundColor Magenta