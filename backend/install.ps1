# Installation Script for Windows PowerShell
# Run this script to set up the backend

Write-Host "=== Adaptive Viva Examiner - Backend Installation ===" -ForegroundColor Cyan
Write-Host ""

# Check Python version
Write-Host "Checking Python version..." -ForegroundColor Yellow
$pythonVersion = python --version 2>&1
Write-Host "Found: $pythonVersion" -ForegroundColor Green

if ($pythonVersion -match "Python 3\.([0-9]+)") {
    $minorVersion = [int]$matches[1]
    if ($minorVersion -lt 9) {
        Write-Host "ERROR: Python 3.9 or higher is required!" -ForegroundColor Red
        Write-Host "You have Python 3.$minorVersion" -ForegroundColor Red
        Write-Host "Please download Python 3.9+ from https://www.python.org/downloads/" -ForegroundColor Yellow
        exit 1
    }
}

# Create virtual environment
Write-Host ""
Write-Host "Creating virtual environment..." -ForegroundColor Yellow
if (Test-Path "venv") {
    Write-Host "Removing existing venv..." -ForegroundColor Yellow
    Remove-Item -Recurse -Force venv
}
python -m venv venv

# Activate virtual environment
Write-Host "Activating virtual environment..." -ForegroundColor Yellow
& .\venv\Scripts\Activate.ps1

# Upgrade pip
Write-Host ""
Write-Host "Upgrading pip, setuptools, and wheel..." -ForegroundColor Yellow
python -m pip install --upgrade pip setuptools wheel

# Install dependencies
Write-Host ""
Write-Host "Installing dependencies..." -ForegroundColor Yellow
Write-Host "This may take a few minutes..." -ForegroundColor Cyan

# Install in stages for better error handling
Write-Host ""
Write-Host "[1/5] Installing web framework..." -ForegroundColor Cyan
pip install fastapi==0.104.1 uvicorn[standard]==0.24.0 python-multipart==0.0.6

Write-Host "[2/5] Installing data validation..." -ForegroundColor Cyan
pip install pydantic==2.5.0 pydantic-settings==2.1.0

Write-Host "[3/5] Installing utilities..." -ForegroundColor Cyan
pip install python-dotenv==1.0.0 httpx==0.25.1 requests==2.31.0

Write-Host "[4/5] Installing testing tools..." -ForegroundColor Cyan
pip install pytest==7.4.3 pytest-asyncio==0.21.1

Write-Host "[5/5] Installing IBM services..." -ForegroundColor Cyan
pip install ibm-watson-machine-learning ibm-cloud-sdk-core cloudant

# Verify installation
Write-Host ""
Write-Host "Verifying installation..." -ForegroundColor Yellow
$packages = @("fastapi", "uvicorn", "pydantic", "ibm-watson-machine-learning")
$allInstalled = $true

foreach ($package in $packages) {
    $installed = pip show $package 2>&1
    if ($installed -match "Name: $package") {
        Write-Host "✓ $package installed" -ForegroundColor Green
    } else {
        Write-Host "✗ $package NOT installed" -ForegroundColor Red
        $allInstalled = $false
    }
}

Write-Host ""
if ($allInstalled) {
    Write-Host "=== Installation Complete! ===" -ForegroundColor Green
    Write-Host ""
    Write-Host "Next steps:" -ForegroundColor Cyan
    Write-Host "1. Update .env file with your IBM credentials"
    Write-Host "2. Run: python main.py"
    Write-Host "3. Access API at: http://localhost:8000"
} else {
    Write-Host "=== Installation had some issues ===" -ForegroundColor Yellow
    Write-Host "Please check the errors above and try manual installation" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "Press any key to exit..."
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")

# Made with Bob
