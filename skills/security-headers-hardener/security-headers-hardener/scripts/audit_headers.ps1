param([string]$Url = "https://example.com")
$required = @(
  "Strict-Transport-Security",
  "Content-Security-Policy",
  "X-Content-Type-Options",
  "Referrer-Policy",
  "X-Frame-Options"
)
$resp = Invoke-WebRequest -Uri $Url -Method Head -UseBasicParsing -TimeoutSec 10
foreach ($h in $required) {
  $val = $resp.Headers[$h]
  $status = if ($val) { "PRESENT" } else { "MISSING" }
  "{0,-28} {1} {2}" -f $h, $status, $val
}
