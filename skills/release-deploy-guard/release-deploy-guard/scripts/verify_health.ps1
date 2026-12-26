param(
  [Parameter(Mandatory = $false)]
  [string]$Url = "https://example.com",
  [int]$MaxLatencyMs = 2000
)

$sw = [System.Diagnostics.Stopwatch]::StartNew()
try {
  $resp = Invoke-WebRequest -Uri $Url -Method Get -TimeoutSec 10 -UseBasicParsing
  $sw.Stop()
  $ok = ($resp.StatusCode -ge 200 -and $resp.StatusCode -lt 300 -and $sw.ElapsedMilliseconds -le $MaxLatencyMs)
  [PSCustomObject]@{
    Url       = $Url
    Status    = $resp.StatusCode
    LatencyMs = $sw.ElapsedMilliseconds
    Passed    = $ok
  } | Format-Table -AutoSize
  if (-not $ok) { exit 1 }
} catch {
  $sw.Stop()
  Write-Error "Health check failed for $Url : $($_.Exception.Message)"
  exit 1
}
