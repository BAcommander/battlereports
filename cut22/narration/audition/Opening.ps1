[CmdletBinding()]
param([switch]$Generate,[ValidateSet('Eldrin','Sawyer','Wyatt','All')][string]$Name='All')
$ErrorActionPreference='Stop'
$voiceIDs=[ordered]@{Eldrin='6WwXjDDEMyNmFG95zycZ';Sawyer='8dEUmyPMdDdK91vboYih';Wyatt='FrS6cKLB1wg4WYgPa9GW'}
$transcript=Join-Path $PSScriptRoot 'lines.json'
if ([Convert]::ToHexString([Security.Cryptography.SHA256]::HashData([Text.Encoding]::UTF8.GetBytes([IO.File]::ReadAllText($transcript).Replace([string][char]13,'')))) -ne '5E9485B78EFA3B2B50B59F01C001DB072051D1662B61F58052CE76791D518E87') { throw 'The approved script has changed.' }
$scenes=Get-Content $transcript -Raw -Encoding utf8 | ConvertFrom-Json
$words=($scenes[0].lines | ForEach-Object { $_[2] }) -join ' '
if ($words.Length -ne 142 -or $scenes[0].end -ne 13) { throw 'Opening length changed.' }
$payload=@{text=$words;model_id='eleven_v4';language_code='en'} | ConvertTo-Json -Compress
$directory=Join-Path $PSScriptRoot '../../../work/sawyer/requests'
[void][IO.Directory]::CreateDirectory($directory)
$plan=@($voiceIDs.Keys | Where-Object { ($Name -eq 'All' -or $Name -eq $_) -and !(Test-Path -LiteralPath (Join-Path $PSScriptRoot "$_.mp3")) -and !(Test-Path -LiteralPath (Join-Path $directory "$_.json")) })
if (!$plan.Count) { Write-Host 'All requested openings already cached. No calls made.';exit 0 }
Write-Host ('Opening only. ' + ($plan -join ', ') + ' / '+ ($words.Length*$plan.Count)+' characters total.')
if (!$Generate) { Write-Host 'Dry run. No requests made.';exit 0 }
$keyPath=Join-Path ([Environment]::GetFolderPath('LocalApplicationData')) 'BACommander/ElevenLabs-Audition.dpapi'
$handler=[Net.Http.HttpClientHandler]::new()
$handler.AllowAutoRedirect=$false
$client=[Net.Http.HttpClient]::new($handler)
$client.Timeout=[TimeSpan]::FromSeconds(90)
$secret=$null
try {
    $secret=ConvertTo-SecureString -String ([IO.File]::ReadAllText($keyPath))
    $client.DefaultRequestHeaders.Add('xi-api-key', [Net.NetworkCredential]::new('', $secret).Password)
    foreach ($voice in $plan) {
        $dest=Join-Path $directory "$voice.json"
        $pending=Join-Path $directory "$voice.pending"
        if (Test-Path -LiteralPath $pending) { Write-Host 'Previous request status unknown. Check generation history before retrying.';exit 2 }
        $uri='https://api.elevenlabs.io/v1/text-to-speech/'+$voiceIDs[$voice]+'/with-timestamps?output_format=mp3_44100_192'
        $body=[Net.Http.StringContent]::new($payload,[Text.Encoding]::UTF8,'application/json')
        $response=$null
        try {
            [IO.File]::Open($pending,[IO.FileMode]::CreateNew).Close()
            $response=$client.PostAsync($uri,$body).GetAwaiter().GetResult()
            $reply=$response.Content.ReadAsStringAsync().GetAwaiter().GetResult()
            if (!$response.IsSuccessStatusCode) {
                $reason='unknown'
                try {
                    $err=$reply | ConvertFrom-Json
                    foreach ($code in @($err.detail.status,$err.detail.code,$err.error.code,$err.code)) {
                        if ($code -cmatch '^[a-z][a-z_]{2,45}$') {$reason=$code;break}
                    }
                } catch {}
                Write-Host ($voice+' HTTP '+[int]$response.StatusCode+' ('+$reason+')')
                foreach ($scope in @('text_to_speech','voices_read','voices_write','models_read','voice_id','model_id','output_format','eleven_v4')) {
                    if ($reply.Contains($scope)) { Write-Host "Related field $scope" }
                }
                if ([int]$response.StatusCode -in @(400,401,403,404,422)) {[IO.File]::Delete($pending)}
                exit 3
            }
            $data=$reply | ConvertFrom-Json
            if (!$data.audio_base64 -or $data.audio_base64.Length -lt 1000) {throw 'No audio'}
            $characters='unreported'
            if ($response.Headers.Contains('character-cost')) {
                $value=($response.Headers.GetValues('character-cost') -join '')
                if ($value -match '^[0-9.]+$') {$characters=$value}
            }
            $take=@{model='eleven_v4';voice=$voice;voice_id=$voiceIDs[$voice];text=$words;cost=$characters;audio_base64=$data.audio_base64;alignment=$data.alignment}
            [IO.File]::WriteAllText($pending,($take | ConvertTo-Json -Depth 8 -Compress),[Text.UTF8Encoding]::new($false))
            [IO.File]::Move($pending,$dest)
            Write-Host "$voice received. Character cost $characters. Timing entries $($data.alignment.characters.Count)."
        } finally {if ($null -ne $response) {$response.Dispose()}; $body.Dispose()}
    }
} catch {Write-Host 'Stopped without retrying. Check connection, encrypted key and any pending request.';exit 4}
finally {if ($null -ne $secret) {$secret.Dispose()}; $client.Dispose()}
