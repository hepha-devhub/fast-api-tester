param(
  [string] $HostName = "127.0.0.1",
  [int]    $Port = 8000,
  [switch] $Reload
)

# PowerShell 스크립트 위치 기준으로 .venv의 python을 사용합니다.
$python = Join-Path $PSScriptRoot ".venv\\Scripts\\python.exe"

if (-not (Test-Path $python)) {
  Write-Error "가상환경(.venv)이 없습니다. 먼저 'python -m venv .venv' 후 'pip install -r requirements.txt'를 실행하세요."
  exit 1
}

$args = @(
  "-m", "uvicorn", "app.main:app",
  "--host", $HostName,
  "--port", $Port
)

if ($Reload) {
  $args += "--reload"
}

& $python @args

