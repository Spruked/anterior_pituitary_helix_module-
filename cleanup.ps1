# Clean up unwanted folder
param(
    [switch]$Monitor
)

$unwantedFolder = "modules\containerized_anterior_pituitary_helix"
$fullPath = Join-Path $PSScriptRoot $unwantedFolder

function Remove-UnwantedFolder {
    if (Test-Path $fullPath) {
        Write-Host "Removing unwanted folder: $fullPath"
        Remove-Item -Recurse -Force $fullPath
        Write-Host "✅ Folder removed"
        return $true
    } else {
        Write-Host "ℹ️ Folder not present"
        return $false
    }
}

# Initial cleanup
$removed = Remove-UnwantedFolder

if ($Monitor) {
    Write-Host "🔍 Monitoring for unwanted folder... (Press Ctrl+C to stop)"
    while ($true) {
        Start-Sleep -Seconds 5
        if (Test-Path $fullPath) {
            Write-Host "$(Get-Date): Folder reappeared!"
            Remove-UnwantedFolder
        }
    }
} elseif ($removed) {
    Write-Host "Cleanup completed. Folder was removed."
} else {
    Write-Host "No cleanup needed. Folder was not present."
}