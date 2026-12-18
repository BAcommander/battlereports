[CmdletBinding()]
param([switch]$SelfTest,[switch]$Check)
$ErrorActionPreference = 'Stop'
$directory = Join-Path ([Environment]::GetFolderPath('LocalApplicationData')) 'BACommander'
$destination = Join-Path $directory 'ElevenLabs-Audition.dpapi'
function Test-ElevenLabsVoiceList {
    param([System.Security.SecureString]$Secret)
    Add-Type -AssemblyName System.Net.Http
    $handler = [System.Net.Http.HttpClientHandler]::new()
    $handler.AllowAutoRedirect = $false
    $client = [System.Net.Http.HttpClient]::new($handler)
    $client.Timeout = [TimeSpan]::FromSeconds(20)
    $response = $null
    try {
        $client.DefaultRequestHeaders.Add('xi-api-key', [System.Net.NetworkCredential]::new('', $Secret).Password)
        $response = $client.GetAsync('https://api.elevenlabs.io/v2/voices?page_size=1').GetAwaiter().GetResult()
        if (!$response.IsSuccessStatusCode) {
            $reply = $response.Content.ReadAsStringAsync().GetAwaiter().GetResult()
            $reason = 'unspecified'
            try {
                $err = $reply | ConvertFrom-Json
                foreach ($code in @($err.detail.status,$err.detail.code,$err.error.code,$err.code)) {
                    if ($code -cmatch '^[a-z][a-z_]{2,45}$') { $reason = $code; break }
                }
            } catch {}
            Write-Host ("ElevenLabs returned HTTP " + [int]$response.StatusCode + " ($reason).")
            if ($reason -eq 'missing_permissions' -and $reply -match 'voices_read') {
                Write-Host 'Authenticated but no Voices read permission. Only preset IDs can be used.'
                $script:presetsOnly = $true
                return $true
            }
            Write-Host 'Check the key and the Voices read permission.'
            return $false
        }
        $data = $response.Content.ReadAsStringAsync().GetAwaiter().GetResult() | ConvertFrom-Json
        return ($null -ne $data.PSObject.Properties['voices'])
    } catch {
        Write-Host 'Could not verify the ElevenLabs connection. Check your network and key permissions.'
        return $false
    } finally {
        if ($null -ne $response) { $response.Dispose() }
        $client.Dispose()
    }
}
if ($SelfTest) {
    $test = [System.Security.SecureString]::new()
    $test.AppendChar('x')
    $test.MakeReadOnly()
    $roundTrip = ConvertTo-SecureString -String (ConvertFrom-SecureString -SecureString $test)
    if ($roundTrip.Length -ne 1) {throw 'Offline check failed'}
    $test.Dispose()
    $roundTrip.Dispose()
    Write-Host 'Offline encryption check passed. No credentials saved or network requests made.'
    exit 0
}
$key = $null
try {
    if ($Check) {
        if (!(Test-Path -LiteralPath $destination)) {
            Write-Host 'No BA Commander audition key saved.'
            exit 1
        }
        $key = ConvertTo-SecureString -String ([IO.File]::ReadAllText($destination))
    } else {
        Write-Host 'BA Commander | ElevenLabs API connection'
        Write-Host 'This checks the voice list only. It does not upload any narration or generate speech.'
        Write-Host 'If the check succeeds, you can save the key encrypted for this Windows account outside the project.'
        Write-Host 'Use a restricted key with Text to Speech access. Voices read access is optional for known voice IDs.'
        $key = Read-Host -Prompt 'Paste the key privately here and press Enter' -AsSecureString
        if ($key.Length -eq 0) {Write-Host 'Cancelled. No changes made.'; exit 1}
    }
    if (!(Test-ElevenLabsVoiceList -Secret $key)) {exit 1}
    if (!$script:presetsOnly) { Write-Host 'Voice list accessible. Speech generation has not been tested.' }
    if (!$Check) {
        Write-Host $destination
        if ((Read-Host 'Save or replace the encrypted audition key here? [y/N]') -match '^(?i:y|yes)$') {
            [void][IO.Directory]::CreateDirectory($directory)
            [IO.File]::WriteAllText($destination,(ConvertFrom-SecureString -SecureString $key))
            Write-Host 'Connected. Tell Codex the key is ready. Never paste your key into chat.'
        } else {Write-Host 'Verification only. No key saved.'}
    }
} catch {
    Write-Host 'Setup could not finish. No secret details were printed.'
    exit 1
} finally {
    if ($null -ne $key) {$key.Dispose()}
}
