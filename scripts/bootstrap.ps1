$ErrorActionPreference = "Stop"

function Invoke-Step {
	param(
		[Parameter(Mandatory = $true)]
		[string]$Command
	)

	Invoke-Expression $Command
	if ($LASTEXITCODE -ne 0) {
		throw "Command failed with exit code ${LASTEXITCODE}: $Command"
	}
}

if (-not (Test-Path ".\\.venv\\Scripts\\python.exe")) {
	Write-Host "[1/4] Creating virtual environment (.venv)..."
	Invoke-Step "python -m venv .venv"
} else {
	Write-Host "[1/4] Reusing existing virtual environment (.venv)..."
}

Write-Host "[2/4] Upgrading pip..."
Invoke-Step ".\\.venv\\Scripts\\python.exe -m pip install --upgrade pip"

Write-Host "[3/4] Installing dependencies..."
Invoke-Step ".\\.venv\\Scripts\\python.exe -m pip install -r requirements.txt"

Write-Host "[4/4] Running test suite..."
Invoke-Step ".\\.venv\\Scripts\\python.exe -m pytest"

Write-Host "Bootstrap complete."
Write-Host "Next steps:"
Write-Host "  1) .\.venv\Scripts\Activate.ps1"
Write-Host "  2) python secure_store/setup_secrets.py"
Write-Host "  3) python app/main.py"
