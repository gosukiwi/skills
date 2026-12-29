#Requires -Version 5.1
<#
.SYNOPSIS
Update sourced skills from their upstream GitHub directories.
#>
[CmdletBinding()]
param(
    [switch]$Help,
    [string]$SkillsDir,
    [string]$ApiRoot = 'https://api.github.com',
    [string]$RawRoot = 'https://raw.githubusercontent.com'
)

$ErrorActionPreference = 'Stop'
if ($Help) { Get-Help $PSCommandPath -Full; exit 0 }
$RepoRoot = Split-Path -Parent $PSScriptRoot
if (-not $SkillsDir) { $SkillsDir = Join-Path $RepoRoot 'skills' }
$SkillsDir = [System.IO.Path]::GetFullPath($SkillsDir)
if (-not [System.IO.Path]::GetPathRoot($SkillsDir).Equals($SkillsDir)) { $SkillsDir = $SkillsDir.TrimEnd('\', '/') }
$Headers = @{ Accept = 'application/vnd.github+json'; 'X-GitHub-Api-Version' = '2022-11-28' }
if ($env:GH_TOKEN) { $Headers.Authorization = "Bearer $env:GH_TOKEN" }
elseif ($env:GITHUB_TOKEN) { $Headers.Authorization = "Bearer $env:GITHUB_TOKEN" }

function Read-BlobUrl([string]$Url) {
    $Match = [regex]::Match($Url, '^https://github\.com/([^/]+)/([^/]+)/blob/([^/]+)/(.*)$')
    if (-not $Match.Success) { return $null }
    return [pscustomobject]@{ Owner = $Match.Groups[1].Value; Repo = $Match.Groups[2].Value; Ref = $Match.Groups[3].Value; File = $Match.Groups[4].Value }
}

function Get-UpstreamFiles($Info, [string]$Prefix) {
    $EncodedRef = [uri]::EscapeDataString($Info.Ref)
    $Uri = '{0}/repos/{1}/{2}/git/trees/{3}?recursive=1' -f $ApiRoot.TrimEnd('/'), $Info.Owner, $Info.Repo, $EncodedRef
    $Response = Invoke-RestMethod -Uri $Uri -Headers $Headers
    if ($Response.truncated) { Write-Warning 'Tree listing was truncated; some files may be missing.' }
    foreach ($Entry in $Response.tree) {
        if ($Entry.type -ne 'blob') { continue }
        if (-not $Prefix -or ($Entry.path -ne $Prefix -and $Entry.path.StartsWith($Prefix + '/'))) {
            if ($Prefix) { $Entry.path.Substring($Prefix.Length + 1) } else { $Entry.path }
        }
    }
}

function Get-ContentHash([string]$Path) {
    return (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash
}

function Update-Skill([string]$SourceFile) {
    $SkillDir = Split-Path -Parent $SourceFile
    $Name = Split-Path -Leaf $SkillDir
    $Metadata = Get-Content -LiteralPath $SourceFile -Raw | ConvertFrom-Json
    $Info = Read-BlobUrl $Metadata.repo
    if (-not $Info) { Write-Host "skip      $Name (could not parse repo URL)"; return 11 }
    $Prefix = Split-Path -Parent $Info.File
    $Prefix = $Prefix.Replace('\', '/')
    if ($Prefix -eq '.') { $Prefix = '' }

    Write-Host $Name
    try { $Files = @(Get-UpstreamFiles $Info $Prefix) }
    catch { Write-Warning $_.Exception.Message; Write-Host '  fail      (could not list upstream directory)'; return 11 }
    if ($Files.Count -eq 0) { Write-Host '  fail      (no files found under upstream skill directory)'; return 11 }

    $Updated = 0; $Failed = 0
    foreach ($Relative in $Files) {
        if ($Relative -eq 'source.json') { continue }
        $Destination = Join-Path $SkillDir $Relative
        $Temp = [System.IO.Path]::GetTempFileName()
        $PrefixPath = if ($Prefix) { $Prefix + '/' } else { '' }
        $RawUrl = '{0}/{1}/{2}/{3}/{4}{5}' -f $RawRoot.TrimEnd('/'), $Info.Owner, $Info.Repo, $Info.Ref, $PrefixPath, $Relative
        try {
            Invoke-WebRequest -Uri $RawUrl -Headers $Headers -OutFile $Temp -UseBasicParsing
            if ((Test-Path -LiteralPath $Destination -PathType Leaf) -and (Get-ContentHash $Temp) -eq (Get-ContentHash $Destination)) {
                Write-Host "  unchanged $Relative"
            }
            else {
                [void](New-Item -ItemType Directory -Path (Split-Path -Parent $Destination) -Force)
                Move-Item -LiteralPath $Temp -Destination $Destination -Force
                Write-Host "  updated   $Relative"; $Updated++
            }
        }
        catch { Write-Warning $_.Exception.Message; Write-Host "  fail      $Relative"; $Failed++ }
        finally { if (Test-Path -LiteralPath $Temp) { Remove-Item -LiteralPath $Temp -Force } }
    }

    $Pruned = 0
    foreach ($LocalFile in Get-ChildItem -LiteralPath $SkillDir -File -Recurse -Force) {
        $Relative = $LocalFile.FullName.Substring($SkillDir.TrimEnd('\').Length + 1).Replace('\', '/')
        if ($Relative -ne 'source.json' -and $Files -cnotcontains $Relative) {
            Remove-Item -LiteralPath $LocalFile.FullName -Force
            Write-Host "  pruned   $Relative"; $Pruned++
        }
    }
    foreach ($Directory in Get-ChildItem -LiteralPath $SkillDir -Directory -Recurse -Force | Sort-Object { $_.FullName.Length } -Descending) {
        if (-not (Get-ChildItem -LiteralPath $Directory.FullName -Force)) { Remove-Item -LiteralPath $Directory.FullName -Force }
    }
    if ($Failed) { return 11 }
    if ($Updated -or $Pruned) { return 0 }
    return 10
}

$Updated = 0; $Unchanged = 0; $Skipped = 0
foreach ($SourceFile in Get-ChildItem -LiteralPath $SkillsDir -Filter source.json -File -Recurse) {
    $Status = Update-Skill $SourceFile.FullName
    switch ($Status) {
        0 { $Updated++ }
        10 { $Unchanged++ }
        11 { $Skipped++ }
        default { $Skipped++ }
    }
}
Write-Host ''
Write-Host "Updated $Updated, unchanged $Unchanged, skipped $Skipped."
exit 0
