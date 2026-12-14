$ErrorActionPreference = "Stop"
$base = "http://127.0.0.1:8000"
$cookieJar = "bestcars-cookies.txt"

# Get the login page to obtain both the CSRF cookie and form token.
$html = curl.exe -sS -c $cookieJar "$base/login/"
$match = [regex]::Match(($html -join "`n"), 'name="csrfmiddlewaretoken"\s+value="([^"]+)"')
if (-not $match.Success) { throw "Could not read the CSRF token. Confirm Django is running at $base." }
$csrf = $match.Groups[1].Value

# The demo account is created by: python manage.py seed_demo
curl.exe -sS -i -c $cookieJar -b $cookieJar -X POST `
  -H "Referer: $base/login/" `
  --data-urlencode "csrfmiddlewaretoken=$csrf" `
  --data-urlencode "username=demo" `
  --data-urlencode "password=DemoPass123!" `
  "$base/login/" 2>&1 | Tee-Object -FilePath "loginuser"

# The app's logout route ends the current session.
curl.exe -sS -i -c $cookieJar -b $cookieJar "$base/logout/" 2>&1 |
  Tee-Object -FilePath "logoutuser"

Write-Host "Saved loginuser and logoutuser. These are real responses from your local server."
