# PowerShell demo runner: runs tests and opens HTML report
Set-StrictMode -Version Latest
if (-not (Test-Path -Path "reports")) { New-Item -ItemType Directory -Path "reports" | Out-Null }
Write-Host "Running pytest and generating HTML report..."
py -m pytest --html=reports/report.html --self-contained-html
if (Test-Path -Path "reports\report.html") {
    Write-Host "Opening report in default browser..."
    Start-Process "reports\report.html"
} else {
    Write-Host "Report not found: reports\report.html"
}
