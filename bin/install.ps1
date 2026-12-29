#Requires -Version 5.1
<#
.SYNOPSIS
Install this repo's skills into one or more agent skills directories.
.DESCRIPTION
Copies are the Windows default. --link creates symbolic links instead and
requires Administrator or Developer Mode. Only repo-owned entries are changed.
#>
[CmdletBinding()]
param([Parameter(ValueFromRemainingArguments = $true)][string[]]$Arguments)

$ErrorActionPreference = 'Stop'
$RepoRoot = Split-Path -Parent $PSScriptRoot
$SkillsDir = Join-Path $RepoRoot 'skills'
$HomeDir = [Environment]::GetFolderPath('UserProfile')
$ClaudeDest = Join-Path $HomeDir '.claude/skills'
$AgentsDest = Join-Path $HomeDir '.agents/skills'
$AntigravityDest = Join-Path $HomeDir '.gemini/antigravity-cli/skills'

function Usage {
    @'
Install this repo's skills into an agent's skills directory.

Usage: bin/install.ps1 [options]

Options:
  --dest DIR       Install into DIR (repeatable)
  --claude         Install into ~/.claude/skills (Claude Code)
  --agents         Install into ~/.agents/skills (Codex, Cursor, other agents)
  --antigravity    Install into ~/.gemini/antigravity-cli/skills (Antigravity CLI)
  --agy            Alias for --antigravity
  --both           Install into both ~/.claude/skills and ~/.agents/skills
  --all            Install into Claude Code, ~/.agents/skills, and Antigravity CLI
  --copy           Copy the files instead of symlinking (the Windows default)
  --link           Create symbolic links (requires Administrator or Developer Mode)
  --update         git pull --ff-only before installing
  --force          Replace anything already at a matching name (one-time migration)
  -y, --yes        With no destination option, skip the prompt (uses ~/.claude/skills)
  -h, --help       Show this help

With no destination option it asks where to install, defaulting to
~/.claude/skills. Destination options can be combined (e.g. --claude --agents).
Safe to re-run: it refreshes what it installed, skips any skill it didn't
create, and prunes entries whose source is gone from this repo.
'@
}

$Claude = $false; $Agents = $false; $Antigravity = $false; $Agy = $false
$Both = $false; $All = $false; $Copy = $false; $Link = $false
$Update = $false; $Force = $false; $Yes = $false
$Dest = @()
for ($Index = 0; $Index -lt $Arguments.Count; $Index++) {
    $Argument = $Arguments[$Index]
    switch -Regex ($Argument) {
        '^(-h|--help)$' { Usage; exit 0 }
        '^--dest$' {
            if (++$Index -ge $Arguments.Count) { throw '--dest needs a directory' }
            $Dest += $Arguments[$Index]
        }
        '^--dest=(.+)$' { $Dest += $Matches[1] }
        '^--claude$' { $Claude = $true }
        '^--agents$' { $Agents = $true }
        '^(--antigravity|--agy)$' { $Antigravity = $true }
        '^--both$' { $Both = $true }
        '^--all$' { $All = $true }
        '^--copy$' { $Copy = $true }
        '^--link$' { $Link = $true }
        '^--update$' { $Update = $true }
        '^--force$' { $Force = $true }
        '^(-y|--yes)$' { $Yes = $true }
        default { throw "Unknown option: $Argument (try --help)" }
    }
}
if ($Copy -and $Link) { throw 'Use only one of --copy and --link.' }
if (-not (Test-Path -LiteralPath $SkillsDir -PathType Container)) {
    throw "Could not find skills/ next to this script (looked in $RepoRoot)."
}

$UseCopy = $true
if ($Link) { $UseCopy = $false }
$UseLink = -not $UseCopy

# PowerShell binds named parameters before this point; collect any remaining
# positional values as custom destinations as well.
$Destinations = [System.Collections.Generic.List[string]]::new()
foreach ($Value in $Dest) { [void]$Destinations.Add($Value) }
if ($Claude) { [void]$Destinations.Add($ClaudeDest) }
if ($Agents) { [void]$Destinations.Add($AgentsDest) }
if ($Antigravity -or $Agy) { [void]$Destinations.Add($AntigravityDest) }
if ($Both) { [void]$Destinations.Add($ClaudeDest); [void]$Destinations.Add($AgentsDest) }
if ($All) { [void]$Destinations.Add($ClaudeDest); [void]$Destinations.Add($AgentsDest); [void]$Destinations.Add($AntigravityDest) }

if ($Destinations.Count -eq 0) {
    if (-not $Yes -and -not [Console]::IsInputRedirected) {
        Write-Host ''
        Write-Host 'Where should I install the skills?'
        Write-Host "  1) $ClaudeDest  (Claude Code)"
        Write-Host "  2) $AgentsDest  (Codex, Cursor, other agents)"
        Write-Host "  3) $AntigravityDest  (Antigravity CLI)"
        Write-Host '  4) All of the above'
        Write-Host '  5) A custom path'
        Write-Host -NoNewline 'Choose (comma/space-separated, e.g. 1,2) [1]: '
        $Answer = Read-Host
        if ([string]::IsNullOrWhiteSpace($Answer)) { $Answer = '1' }
        foreach ($Choice in ($Answer -split '[\s,]+')) {
            switch ($Choice) {
                '1' { [void]$Destinations.Add($ClaudeDest) }
                '2' { [void]$Destinations.Add($AgentsDest) }
                '3' { [void]$Destinations.Add($AntigravityDest) }
                '4' { [void]$Destinations.Add($ClaudeDest); [void]$Destinations.Add($AgentsDest); [void]$Destinations.Add($AntigravityDest) }
                '5' { $Custom = Read-Host 'Path'; if ([string]::IsNullOrWhiteSpace($Custom)) { throw 'No path given.' }; [void]$Destinations.Add($Custom) }
                default { throw "Unrecognized choice: $Choice" }
            }
        }
    }
    else { [void]$Destinations.Add($ClaudeDest) }
}

if ($Update) {
    if (-not (Get-Command git -ErrorAction SilentlyContinue)) { throw '--update needs git, which is not installed.' }
    if (-not (Test-Path -LiteralPath (Join-Path $RepoRoot '.git'))) { throw "--update needs a git checkout; $RepoRoot is not one." }
    Write-Host "Updating $RepoRoot"
    & git -C $RepoRoot pull --ff-only
    if ($LASTEXITCODE -ne 0) { throw 'git pull --ff-only failed.' }
}

function Resolve-Destination([string]$Path) {
    if ($Path -eq '~') { return $HomeDir }
    if ($Path.StartsWith('~/') -or $Path.StartsWith('~\')) { $Path = Join-Path $HomeDir $Path.Substring(2) }
    if (-not [System.IO.Path]::IsPathRooted($Path)) { $Path = Join-Path (Get-Location).Path $Path }
    $Path = [System.IO.Path]::GetFullPath($Path)
    $Root = [System.IO.Path]::GetPathRoot($Path)
    if ($Path -eq $Root) { return $Root }
    return $Path.TrimEnd('\', '/')
}

function Get-LinkTarget($Item) {
    if ($Item.LinkType) { return $Item.Target }
    return $null
}

function Test-OwnedCopy([string]$Manifest, [string]$Name) {
    return (Test-Path -LiteralPath $Manifest -PathType Leaf) -and
        [bool](Get-Content -LiteralPath $Manifest | Where-Object { $_ -ceq $Name } | Select-Object -First 1)
}

function Install-Into([string]$Destination) {
    $Manifest = Join-Path $Destination '.install-skills-manifest'
    $Installed = [System.Collections.Generic.List[string]]::new()
    $Script:Failed = 0
    $Linked = 0; $Refreshed = 0; $Unchanged = 0; $Skipped = 0; $Pruned = 0
    [void](New-Item -ItemType Directory -Path $Destination -Force)
    Write-Host "Installing skills from $SkillsDir"
    Write-Host "                    to $Destination"

    foreach ($Entry in Get-ChildItem -LiteralPath $SkillsDir -Force) {
        $Name = $Entry.Name
        $Target = Join-Path $Destination $Name
        $WasRefresh = $false
        $Existing = Get-Item -LiteralPath $Target -Force -ErrorAction SilentlyContinue
        $ExistingTarget = if ($Existing) { Get-LinkTarget $Existing } else { $null }

        if ($Existing -and $Existing.LinkType -eq 'SymbolicLink' -and -not $UseCopy) {
            if ($ExistingTarget -eq $Entry.FullName) {
                Write-Host "  ok      $Name"; $Unchanged++; continue
            }
            if (-not $Force) { Write-Host "  skip    $Name (symlink to $ExistingTarget)"; $Skipped++; continue }
            Remove-Item -LiteralPath $Target -Force
            $Existing = $null
        }

        if (Test-Path -LiteralPath $Target) {
            if (($UseCopy -and (Test-OwnedCopy $Manifest $Name)) -or $Force) {
                try { Remove-Item -LiteralPath $Target -Recurse -Force -ErrorAction Stop; $WasRefresh = $true }
                catch { Write-Host "  fail    $Name"; $Script:Failed++; continue }
            }
            else { Write-Host "  skip    $Name (already exists, not ours)"; $Skipped++; continue }
        }

        try {
            if ($UseCopy) {
                Copy-Item -LiteralPath $Entry.FullName -Destination $Target -Recurse -Force -ErrorAction Stop
                [void]$Installed.Add($Name)
                if ($WasRefresh) { Write-Host "  refresh $Name"; $Refreshed++ }
                else { Write-Host "  copied  $Name"; $Linked++ }
            }
            else {
                New-Item -ItemType SymbolicLink -Path $Target -Target $Entry.FullName -ErrorAction Stop | Out-Null
                Write-Host "  linked  $Name"; $Linked++
            }
        }
        catch { Write-Host "  fail    $Name ($($_.Exception.Message))"; $Script:Failed++ }
    }

    if ($UseCopy) {
        if (Test-Path -LiteralPath $Manifest -PathType Leaf) {
            foreach ($Old in Get-Content -LiteralPath $Manifest) {
                if ($Old -and $Installed -cnotcontains $Old -and (Test-Path -LiteralPath (Join-Path $Destination $Old))) {
                    try { Remove-Item -LiteralPath (Join-Path $Destination $Old) -Recurse -Force -ErrorAction Stop; Write-Host "  pruned  $Old"; $Pruned++ }
                    catch { Write-Host "  fail    $Old"; $Script:Failed++ }
                }
            }
        }
        $Installed | Sort-Object -Unique | Set-Content -LiteralPath $Manifest -Encoding UTF8
    }
    else {
        foreach ($Item in Get-ChildItem -LiteralPath $Destination -Force) {
            if ($Item.LinkType -eq 'SymbolicLink') {
                $TargetPath = Get-LinkTarget $Item
                if ($TargetPath -and $TargetPath.StartsWith($SkillsDir + [System.IO.Path]::DirectorySeparatorChar, [System.StringComparison]::OrdinalIgnoreCase) -and
                    -not (Test-Path -LiteralPath $TargetPath)) {
                    Remove-Item -LiteralPath $Item.FullName -Force
                    Write-Host "  pruned  $($Item.Name)"; $Pruned++
                }
            }
        }
    }

    Write-Host ''
    Write-Host ('Copied {0}, refreshed {1}, unchanged {2}, skipped {3}, pruned {4}, failed {5}.' -f $Linked, $Refreshed, $Unchanged, $Skipped, $Pruned, $Script:Failed)
    if ($UseCopy) { Write-Host "Copies are snapshots: run 'git -C `"$RepoRoot`" pull' then this script again to refresh them." }
    else { Write-Host "Links point into $RepoRoot, so 'git -C `"$RepoRoot`" pull' updates them." }
    return ($Script:Failed -eq 0)
}

$Resolved = [System.Collections.Generic.List[string]]::new()
foreach ($Destination in $Destinations) {
    $Path = Resolve-Destination $Destination
    if ($Path -and $Resolved -cnotcontains $Path) { [void]$Resolved.Add($Path) }
}

$Ok = $true
foreach ($Destination in $Resolved) {
    try { if (-not (Install-Into $Destination)) { $Ok = $false } }
    catch { Write-Error $_; $Ok = $false }
}
if (-not $Ok) { exit 1 }
exit 0
