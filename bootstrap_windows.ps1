<#
Bootstrap script for a Dell Windows machine (PowerShell).
Purpose: install core developer tools with winget (falls back to instructions), clone your repo, recreate Python venv and install Python packages from pip_freeze_venv.txt, install R packages from r_packages.csv.
Usage: Open PowerShell as Administrator and run: .\bootstrap_windows.ps1
Set $RepoUrl near the top before running or pass it as an argument.
#>
param(
    [string]$RepoUrl = ''
)

function Abort($msg){ Write-Host "ERROR: $msg" -ForegroundColor Red; exit 1 }

Write-Host "Starting Windows bootstrap..." -ForegroundColor Cyan

# Repo URL prompt if not provided
if ([string]::IsNullOrWhiteSpace($RepoUrl)){
    $RepoUrl = Read-Host "Enter Git repo URL to clone (or leave blank to skip clone)"
}

# Check for winget
$hasWinget = (Get-Command winget -ErrorAction SilentlyContinue) -ne $null
if (-not $hasWinget){
    Write-Host "winget not found. Please install App Installer from Microsoft Store or install packages manually." -ForegroundColor Yellow
} else {
    Write-Host "Using winget to install core packages..." -ForegroundColor Green
    # Install Git
    winget install --id Git.Git -e --silent --accept-package-agreements --accept-source-agreements | Out-Null
    # Install Python 3.13 (best-effort). If exact 3.13 id not available, install latest python.
    $pyInstalled = $false
    try { winget install --id Python.Python.3.13 -e --silent --accept-package-agreements --accept-source-agreements; $pyInstalled = $true } catch { }
    if (-not $pyInstalled) { try { winget install --id Python.Python -e --silent --accept-package-agreements --accept-source-agreements } catch { } }
    # Node.js
    try { winget install --id OpenJS.NodeJS -e --silent --accept-package-agreements --accept-source-agreements } catch { }
    # Visual Studio Code
    try { winget install --id Microsoft.VisualStudioCode -e --silent --accept-package-agreements --accept-source-agreements } catch { }
    # R (best-effort)
    try { winget install --id R.R -e --silent --accept-package-agreements --accept-source-agreements } catch { }
}

# Ensure git is available
if (-not (Get-Command git -ErrorAction SilentlyContinue)) { Abort 'git not found. Install Git and re-run the script.' }

# Clone repo if provided
if (-not [string]::IsNullOrWhiteSpace($RepoUrl)){
    $repoName = ($RepoUrl.Split('/') | Select-Object -Last 1) -replace '\.git$',''
    if (Test-Path $repoName) {
        Write-Host "$repoName already exists in current directory, skipping clone." -ForegroundColor Yellow
    } else {
        git clone $RepoUrl || Abort "git clone failed for $RepoUrl"
    }
    if (Test-Path $repoName) { Set-Location $repoName }
}

# Create Python venv and install dependencies
$pythonCmd = Get-Command python -ErrorAction SilentlyContinue
if (-not $pythonCmd) { $pythonCmd = Get-Command python3 -ErrorAction SilentlyContinue }
if ($pythonCmd) {
    $py = $pythonCmd.Path
    Write-Host "Using Python at: $py" -ForegroundColor Green
    & $py -m venv .venv || Abort 'Failed to create venv'
    Write-Host "Activating venv and upgrading pip..." -ForegroundColor Green
    # Activate in PowerShell
    .\.venv\Scripts\Activate.ps1
    python -m pip install --upgrade pip setuptools wheel
    if (Test-Path "pip_freeze_venv.txt"){
        Write-Host "Installing Python packages from pip_freeze_venv.txt..." -ForegroundColor Green
        pip install -r pip_freeze_venv.txt
    } else {
        Write-Host "pip_freeze_venv.txt not found in repo root. Skipping pip install." -ForegroundColor Yellow
    }
    # Deactivate venv
    Deactivate
} else {
    Write-Host "Python not found on PATH. Please install Python 3.13 and re-run." -ForegroundColor Red
}

# Install R packages if Rscript present and r_packages.csv exists
if (Get-Command Rscript -ErrorAction SilentlyContinue) {
    if (Test-Path "r_packages.csv"){
        Write-Host "Installing R packages from r_packages.csv..." -ForegroundColor Green
        $rInstall = "pkgs <- read.csv('r_packages.csv')$Package; install.packages(pkgs, repos='https://cran.rstudio.com/')"
        # Use Rscript to run installation; write a small R script to avoid escaping issues
        $tmpR = [System.IO.Path]::GetTempFileName() + '.R'
        "pkgs <- read.csv('r_packages.csv')$Package\ninstall.packages(pkgs, repos='https://cran.rstudio.com/')" | Out-File -FilePath $tmpR -Encoding ascii
        Rscript $tmpR
        Remove-Item $tmpR -Force
    } else {
        Write-Host "r_packages.csv not found. Skipping R package install." -ForegroundColor Yellow
    }
} else {
    Write-Host "Rscript not found on PATH. Install R and re-run to install R packages." -ForegroundColor Yellow
}

Write-Host "Bootstrap complete. Review any warnings above." -ForegroundColor Cyan
