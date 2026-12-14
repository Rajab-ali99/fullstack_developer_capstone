$ErrorActionPreference = "Stop"
$base = "http://127.0.0.1:8000"
$api = "http://127.0.0.1:5001"

# Run this script while Django and the dealer API are running.
curl.exe -sS -i "$base/review/dealer/1" | Tee-Object -FilePath "getdealerreviews"
curl.exe -sS -i "$base/get_dealers/" | Tee-Object -FilePath "getalldealers"
curl.exe -sS -i "$api/fetchDealer/1" | Tee-Object -FilePath "getdealerbyid"
curl.exe -sS -i "$base/get_dealers/Kansas" | Tee-Object -FilePath "getdealersbyState"
curl.exe -sS -i "$base/get_cars/" | Tee-Object -FilePath "getallcarmakes"
curl.exe -sS -i "$base/analyze_review/Fantastic%20services" | Tee-Object -FilePath "analyzereview"

Write-Host "Saved API evidence files in the current directory."
