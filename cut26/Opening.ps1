# Select an approved preview. N003 is always reused locally.
[CmdletBinding()]
param([switch]$Generate, [ValidateSet('Opening','Matchup','Mission','BloodAngels','ThreeMinutes','SixMinutes','Remaining')][string]$Batch='Opening')
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$archive = Join-Path $root 'work/sawyer/requests'
$cache = Join-Path $root 'work/sawyer/takes'
$voice = '8dEUmyPMdDdK91vboYih'
$uri = "https://api.elevenlabs.io/v1/text-to-speech/$voice/with-timestamps?output_format=mp3_44100_192"
$pilot = @(
    @{id='N001'; text='Even the sons of Sanguinius…'; hash='1038b6f17353a1dfeceddc37fcd69c4945ea8287a973e7102c45425b33d2becd'}
    @{id='N002'; text='must one day face Death.'; hash='e18461528355d5acfaf23f68cc12b90c1576f05f1a1e98096a733d25e7001e82'}
)
if ($Batch -eq 'Remaining') {
    $manifest = [IO.File]::ReadAllText((Join-Path $PSScriptRoot 'remaining-lines.json')).Replace("`r`n","`n")
    $check = [Convert]::ToHexString([Security.Cryptography.SHA256]::HashData([Text.Encoding]::UTF8.GetBytes($manifest)))
    if ($check -ne 'f2367fc764771716794b869af09ca668e284571803e93b4e137637684e647ffd') {throw 'Check remaining script.'}
    $pilot = @($manifest | ConvertFrom-Json)
    if ($pilot.Count -ne 60 -or ($pilot.text -join '').Length -ne 2882) {throw 'Check final take list.'}
} elseif ($Batch -eq 'SixMinutes') {
    $manifest = [IO.File]::ReadAllText((Join-Path $PSScriptRoot 'six-minute-lines.json')).Replace("`r`n","`n")
    $check = [Convert]::ToHexString([Security.Cryptography.SHA256]::HashData([Text.Encoding]::UTF8.GetBytes($manifest)))
    if ($check -ne 'ec1406e41d99ed092ff7faaf99cb041f44474756f8b64723e652714036edede4') {throw 'Check the extension takes.'}
    $pilot = @($manifest | ConvertFrom-Json)
    if ($pilot.Count -ne 40 -or ($pilot.text -join '').Length -ne 1966) {throw 'Check the extension script.'}
} elseif ($Batch -eq 'ThreeMinutes') {
    $manifest = [IO.File]::ReadAllText((Join-Path $PSScriptRoot 'three-minute-lines.json')).Replace("`r`n","`n")
    $check = [Convert]::ToHexString([Security.Cryptography.SHA256]::HashData([Text.Encoding]::UTF8.GetBytes($manifest)))
    if ($check -ne 'a3acb47d60b92ff73db87df86be8201ab79b19f9ff7d9fa74751122d54284eb1') {throw 'Check the approved takes.'}
    $pilot = @($manifest | ConvertFrom-Json)
    if ($pilot.Count -ne 37 -or ($pilot.text -join '').Length -ne 1921) {throw 'Check the three-minute script.'}
} elseif ($Batch -eq 'BloodAngels') {
    $pilot = @(
        @{id='N007'; text='Five Chaplains lead the Blood Angels units into battle.'; hash='196a4aaa0e572f1f4809d83413dcbe7e51ea3aac7eed9650c541da15410e8340'}
        @{id='N008'; text='Six Sanguinary Guard take to the skies.'; hash='19d4007a95d5fa7bf6ca32117fd470be90c968573453f2a843a4a950672a4315'}
        @{id='N009'; text='Two Outrider squads led by mounted Chaplains.'; hash='a4cfc28a09967bf6133e3dd1a6ed4bf1b71f0a8b9ef6cfb85aabba6368f46952'}
    )
    if (($pilot.text -join '').Length -ne 139) {throw 'Check Blood Angels script.'}
} elseif ($Batch -eq 'Mission') {
    $pilot = @(
        @{id='N005'; text='Necrons score by holding objectives.'; hash='5c7d7c67acacc05a51dc52513986b88135fd8f1ed0b1cd5ef7ca3651659dd97e'}
        @{id='N006'; text='The Angels need unit kills in their turn.'; hash='772746d46bba28d373e5d610bfdfe4c9d5efd5564a9a9e846d9a6cc843aa8c25'}
    )
    if (($pilot.text -join '').Length -ne 77) {throw 'Check mission briefing script.'}
} elseif ($Batch -eq 'Matchup') {
    $pilot = @(
        @{id='N004'; text='Five rounds. Purge the Foe versus Take and Hold.'; hash='a9cc5221a4de3a162b15ba84ce527f365bcda04768d936c86b33e8fbc21a824e'}
    )
    if (($pilot.text -join '').Length -ne 48) {throw 'Check matchup script.'}
} elseif (($pilot.text -join '').Length -ne 52) {throw 'Check pilot script.'}
$lines = Get-Content -Raw -LiteralPath (Join-Path $PSScriptRoot 'timeline.json') -Encoding UTF8 | ConvertFrom-Json
$todo = @()
foreach ($line in $pilot) {
    $reviewed = @($lines | Where-Object { $_.id -ceq $line.id -and $_.kind -eq 'Narration' })
    if ($reviewed.Count -ne 1 -or $reviewed[0].text -cne $line.text) {throw 'Pilot differs from reviewed script.'}
    $id = $line.hash
    if ((Test-Path -LiteralPath "$archive/$id.pending") -or
            ((Test-Path -LiteralPath "$archive/$id.original") -and !(Test-Path -LiteralPath "$archive/$id.json"))) {
        throw 'Unresolved request. Check history before retrying.'
    }
    if ((Test-Path -LiteralPath "$cache/$id.mp3") -or (Test-Path -LiteralPath "$cache/$id.json") -or
            (Test-Path -LiteralPath "$archive/$id.json")) {
        Write-Host "$($line.id) already captured. Skipping."
        continue
    }
    Write-Host "$($line.id) $($line.text.Length) characters. $($line.text)"
    $todo += $line
}
if (!$Generate -or !$todo.Count) {Write-Host 'No calls made.'; exit 0}
[void][IO.Directory]::CreateDirectory($archive)
$keyPath = Join-Path ([Environment]::GetFolderPath('LocalApplicationData')) 'BACommander/ElevenLabs-Audition.dpapi'
$handler = [Net.Http.HttpClientHandler]::new()
$handler.AllowAutoRedirect = $false
$client = [Net.Http.HttpClient]::new($handler)
$client.Timeout = [TimeSpan]::FromSeconds(90)
$secret = $null
try {
    if ($Batch -eq 'Remaining') {
        $secret = Read-Host -Prompt 'Temporary ElevenLabs key for remaining lines' -AsSecureString
        if (!$secret.Length) {throw 'No key'}
    } else {
        $secret = ConvertTo-SecureString -String ([IO.File]::ReadAllText($keyPath))
    }
    $client.DefaultRequestHeaders.Add('xi-api-key', [Net.NetworkCredential]::new('', $secret).Password)
    $lastBatch = 0
    foreach ($line in $todo) {
        if ($line.batch -and $line.batch -ne $lastBatch) {
            $lastBatch = $line.batch
            Write-Host "Scene batch $lastBatch of $($pilot[-1].batch)"
        }
        $id = $line.hash
        $pending = "$archive/$id.pending"
        $inputText = @{text=$line.text;model_id='eleven_v4';language_code='en'} | ConvertTo-Json -Compress
        $body = [Net.Http.StringContent]::new($inputText,[Text.Encoding]::UTF8,'application/json')
        $resp = $null
        try {
            [IO.File]::Open($pending,[IO.FileMode]::CreateNew).Close()
            if (Test-Path -LiteralPath "$archive/$id.json") {throw 'Take already captured.'}
            $resp = $client.PostAsync($uri,$body).GetAwaiter().GetResult()
            $reply = $resp.Content.ReadAsStringAsync().GetAwaiter().GetResult()
            if (!$resp.IsSuccessStatusCode) {
                $reason='unknown'
                try {
                    $err = $reply | ConvertFrom-Json
                    foreach ($code in @($err.detail.status,$err.detail.code,$err.error.code,$err.code)) {
                        if ($code -cmatch '^[a-z][a-z_]{2,45}$') { $reason=$code; break }
                    }
                } catch {}
                Write-Host "$($line.id) HTTP $([int]$resp.StatusCode) ($reason). No retries."
                if ([int]$resp.StatusCode -in @(400,401,403,404,422)) {
                    [IO.File]::Move($pending, "$archive/$id.declined.$([Guid]::NewGuid().ToString('N'))")
                }
                exit 3
            }
            [IO.File]::WriteAllText($pending,$reply,[Text.UTF8Encoding]::new($false))
            $res = $reply | ConvertFrom-Json
            if (!$res.audio_base64 -or $res.audio_base64.Length -lt 1000) {throw 'Empty response'}
            $usage = 'unreported'
            if ($resp.Headers.Contains('character-cost')) {
                $v = ($resp.Headers.GetValues('character-cost') -join '')
                if ($v -match '^[0-9.]+$') { $usage = $v }
            }
            $capture = @{voice_id=$voice;model='eleven_v4';cue=$line.id;text=$line.text;cost=$usage;
                audio_base64=$res.audio_base64;alignment=$res.alignment}
            [IO.File]::WriteAllText("$pending.checked",($capture | ConvertTo-Json -Depth 9 -Compress),[Text.UTF8Encoding]::new($false))
            [IO.File]::Move("$pending.checked","$archive/$id.json")
            [IO.File]::Move($pending,"$archive/$id.original")
            Write-Host "$($line.id) received. Character cost $usage. Timing entries $($res.alignment.characters.Count)."
        } finally { if ($null -ne $resp) {$resp.Dispose()}; $body.Dispose() }
    }
} catch {Write-Host 'Stopped without retrying. Check encrypted connection and pending captures.'; exit 4}
finally {if ($null -ne $secret) {$secret.Dispose()}; $client.Dispose()}
