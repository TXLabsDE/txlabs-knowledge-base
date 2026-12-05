param([Parameter(Mandatory=$true)][string]$TrackerHost)
$ErrorActionPreference = 'Stop'
$response = Invoke-RestMethod -Uri "http://${TrackerHost}/api/v1/status" -Method Get -TimeoutSec 10
if ($null -eq $response.extracted) { throw 'Missing extracted data' }
$response.extracted | ConvertTo-Json -Depth 5
