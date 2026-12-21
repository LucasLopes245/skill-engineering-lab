[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [ValidateSet('Push', 'Pull', 'Status')]
    [string]$Mode,
    [string]$LocalSkillsRoot = 'C:\Codex\Skills',
    [string]$OneDriveCodexRoot = 'C:\Users\Thiago\OneDrive - Qualificar TI\Codex',
    [string]$AgentSkillsRoot = 'C:\Users\Thiago\.agents\skills'
)

$ErrorActionPreference = 'Stop'
$OneDriveSkillsRoot = Join-Path $OneDriveCodexRoot 'Skills'
$HistoryRoot = Join-Path $OneDriveCodexRoot '_historico'
$StateRoot = Join-Path $OneDriveCodexRoot '.sync-state'
$StatePath = Join-Path $StateRoot ($env:COMPUTERNAME + '.json')

function Get-FullPath([string]$Path) {
    return [IO.Path]::GetFullPath($Path).TrimEnd('\')
}

function Get-Manifest([string]$Root) {
    $manifest = @{}
    if (!(Test-Path -LiteralPath $Root)) { return $manifest }
    Get-ChildItem -LiteralPath $Root -Directory -Force | ForEach-Object {
        $skillFolder = $_.FullName
        if (Test-Path -LiteralPath (Join-Path $skillFolder 'SKILL.md')) {
            Get-ChildItem -LiteralPath $skillFolder -File -Recurse -Force | ForEach-Object {
                $relative = $_.FullName.Substring($Root.Length).TrimStart('\')
                $manifest[$relative] = (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash
            }
        }
    }
    return $manifest
}

function Test-SameTree([string]$Left, [string]$Right) {
    if (!(Test-Path -LiteralPath $Left) -or !(Test-Path -LiteralPath $Right)) { return $false }
    $leftManifest = Get-TreeManifest $Left
    $rightManifest = Get-TreeManifest $Right
    if ($leftManifest.Count -ne $rightManifest.Count) { return $false }
    foreach ($key in $leftManifest.Keys) {
        if (!$rightManifest.ContainsKey($key) -or $leftManifest[$key] -ne $rightManifest[$key]) { return $false }
    }
    return $true
}

function Test-SameMap([hashtable]$Left, [hashtable]$Right) {
    if ($Left.Count -ne $Right.Count) { return $false }
    foreach ($key in $Left.Keys) {
        if (!$Right.ContainsKey($key) -or [string]$Left[$key] -ne [string]$Right[$key]) { return $false }
    }
    return $true
}

function Get-TreeManifest([string]$Root) {
    $manifest = @{}
    Get-ChildItem -LiteralPath $Root -File -Recurse -Force | ForEach-Object {
        $relative = $_.FullName.Substring($Root.Length).TrimStart('\')
        $manifest[$relative] = (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash
    }
    return $manifest
}

function Write-State([hashtable]$Files, [string]$BackupRunPath) {
    if (!(Test-Path -LiteralPath $StateRoot)) { New-Item -ItemType Directory -Path $StateRoot -Force | Out-Null }
    if (Test-Path -LiteralPath $StatePath) {
        $stateBackup = Join-Path $BackupRunPath '_sync-state.json'
        New-Item -ItemType Directory -Path $BackupRunPath -Force | Out-Null
        Copy-Item -LiteralPath $StatePath -Destination $stateBackup
    }
    $state = [ordered]@{
        schemaVersion = 1
        computerName = $env:COMPUTERNAME
        lastSyncUtc = [DateTime]::UtcNow.ToString('o')
        files = $Files
    }
    $temporary = $StatePath + '.tmp'
    $json = ConvertTo-Json -InputObject $state -Depth 8
    [IO.File]::WriteAllText($temporary, $json, [Text.UTF8Encoding]::new($false))
    Move-Item -LiteralPath $temporary -Destination $StatePath -Force
}

function Get-FileSkillName([string]$RelativePath) {
    return ($RelativePath -split '\\', 2)[0]
}

function Get-Presence([hashtable]$Manifest, [string]$Key) {
    return $Manifest.ContainsKey($Key)
}

function Get-HashOrNull([hashtable]$Manifest, [string]$Key) {
    if ($Manifest.ContainsKey($Key)) { return [string]$Manifest[$Key] }
    return $null
}

if (!(Test-Path -LiteralPath $OneDriveCodexRoot) -or !(Test-Path -LiteralPath $OneDriveSkillsRoot)) {
    throw "A biblioteca central do OneDrive não está disponível em '$OneDriveSkillsRoot'. Confira se o cliente OneDrive terminou a sincronização."
}
if ((Get-FullPath $LocalSkillsRoot) -eq (Get-FullPath $OneDriveSkillsRoot)) {
    throw 'A pasta local e a central do OneDrive não podem ser o mesmo caminho.'
}
if (!(Test-Path -LiteralPath $LocalSkillsRoot) -and $Mode -ne 'Pull') {
    throw "A biblioteca local '$LocalSkillsRoot' não existe; use Pull para inicializá-la."
}
if (!(Test-Path -LiteralPath $LocalSkillsRoot) -and $Mode -eq 'Pull') {
    New-Item -ItemType Directory -Path $LocalSkillsRoot -Force | Out-Null
}

$localManifest = Get-Manifest $LocalSkillsRoot
$remoteManifest = Get-Manifest $OneDriveSkillsRoot
$baseline = @{}
$hasBaseline = Test-Path -LiteralPath $StatePath

if ($hasBaseline) {
    try { $savedState = Get-Content -LiteralPath $StatePath -Raw -Encoding UTF8 | ConvertFrom-Json }
    catch { throw "A linha de base '$StatePath' não pode ser lida. Nenhuma skill foi alterada." }
    if ($savedState.schemaVersion -ne 1 -or $savedState.computerName -ne $env:COMPUTERNAME -or $null -eq $savedState.files) {
        throw "A linha de base '$StatePath' é incompatível ou pertence a outro computador. Nenhuma skill foi alterada."
    }
    foreach ($property in $savedState.files.PSObject.Properties) { $baseline[$property.Name] = [string]$property.Value }
}

$plans = [Collections.Generic.List[object]]::new()
$pending = [Collections.Generic.List[string]]::new()
$blockedSkills = @{}
$allKeys = @($baseline.Keys + $localManifest.Keys + $remoteManifest.Keys | Sort-Object -Unique)

if (!$hasBaseline) {
    $localSkillNames = @(Get-ChildItem -LiteralPath $LocalSkillsRoot -Directory -Force | Where-Object { Test-Path -LiteralPath (Join-Path $_.FullName 'SKILL.md') } | Select-Object -ExpandProperty Name)
    $remoteSkillNames = @(Get-ChildItem -LiteralPath $OneDriveSkillsRoot -Directory -Force | Where-Object { Test-Path -LiteralPath (Join-Path $_.FullName 'SKILL.md') } | Select-Object -ExpandProperty Name)
    $allSkillNames = @($localSkillNames + $remoteSkillNames | Sort-Object -Unique)
    foreach ($skillName in $allSkillNames) {
        $localPackage = Join-Path $LocalSkillsRoot $skillName
        $remotePackage = Join-Path $OneDriveSkillsRoot $skillName
        $localExists = Test-Path -LiteralPath $localPackage
        $remoteExists = Test-Path -LiteralPath $remotePackage
        if ($localExists -and $remoteExists) {
            if (!(Test-SameTree $localPackage $remotePackage)) {
                $blockedSkills[$skillName] = $true
                $pending.Add("${skillName}: as duas cópias diferem e este computador ainda não tem linha de base; nenhuma delas foi escolhida.")
            }
        } elseif ($Mode -eq 'Push' -and $localExists -and !$remoteExists) {
            Get-ChildItem -LiteralPath $localPackage -File -Recurse -Force | ForEach-Object {
                $relative = $_.FullName.Substring($LocalSkillsRoot.Length).TrimStart('\')
                $plans.Add([pscustomobject]@{ Key=$relative; Source=$_.FullName; Destination=(Join-Path $OneDriveSkillsRoot $relative); Hash=(Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash; Skill=$skillName })
            }
        } elseif ($Mode -eq 'Pull' -and $remoteExists -and !$localExists) {
            Get-ChildItem -LiteralPath $remotePackage -File -Recurse -Force | ForEach-Object {
                $relative = $_.FullName.Substring($OneDriveSkillsRoot.Length).TrimStart('\')
                $plans.Add([pscustomobject]@{ Key=$relative; Source=$_.FullName; Destination=(Join-Path $LocalSkillsRoot $relative); Hash=(Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash; Skill=$skillName })
            }
        } elseif ($localExists -or $remoteExists) {
            $blockedSkills[$skillName] = $true
            $pending.Add("${skillName}: a direção solicitada não permite inicializar este pacote automaticamente.")
        }
    }
    if ($Mode -eq 'Status') {
        Write-Output "Este computador ($env:COMPUTERNAME) ainda não tem linha de base. Nenhuma alteração foi feita."
        foreach ($item in $pending) { Write-Output "PENDENTE: $item" }
        if ($plans.Count -gt 0) { Write-Output "Ação possível no modo pedido ($Mode): $($plans.Count) arquivos de skill ausentes no destino." }
        return
    }
    if ($plans.Count -eq 0 -and $pending.Count -gt 0) {
        Write-Output 'Primeira sincronização interrompida para proteger cópias divergentes. Nenhuma alteração foi feita.'
        foreach ($item in $pending) { Write-Output "PENDENTE: $item" }
        return
    }
} else {
    foreach ($key in $allKeys) {
        $basePresent = $baseline.ContainsKey($key)
        $localPresent = Get-Presence $localManifest $key
        $remotePresent = Get-Presence $remoteManifest $key
        $baseHash = Get-HashOrNull $baseline $key
        $localHash = Get-HashOrNull $localManifest $key
        $remoteHash = Get-HashOrNull $remoteManifest $key
        $skillName = Get-FileSkillName $key

        if ($localPresent -eq $remotePresent -and $localHash -eq $remoteHash) { continue }
        if (!$basePresent) {
            if ($localPresent -and !$remotePresent) {
                if ($Mode -eq 'Push') {
                    $plans.Add([pscustomobject]@{ Key=$key; Source=(Join-Path $LocalSkillsRoot $key); Destination=(Join-Path $OneDriveSkillsRoot $key); Hash=$localHash; Skill=$skillName })
                } else {
                    $blockedSkills[$skillName] = $true
                    $pending.Add("${key}: arquivo novo local; use Push para publicá-lo.")
                }
            } elseif (!$localPresent -and $remotePresent) {
                if ($Mode -eq 'Pull') {
                    $plans.Add([pscustomobject]@{ Key=$key; Source=(Join-Path $OneDriveSkillsRoot $key); Destination=(Join-Path $LocalSkillsRoot $key); Hash=$remoteHash; Skill=$skillName })
                } else {
                    $blockedSkills[$skillName] = $true
                    $pending.Add("${key}: arquivo novo no OneDrive; use Pull para trazê-lo.")
                }
            } else {
                $blockedSkills[$skillName] = $true
                $pending.Add("${key}: arquivo novo nos dois lados com conteúdos diferentes.")
            }
            continue
        }
        if (!$localPresent -or !$remotePresent) {
            $blockedSkills[$skillName] = $true
            $pending.Add("${key}: arquivo ausente em um dos lados; exclusões não são propagadas automaticamente.")
            continue
        }
        if ($localHash -eq $baseHash) {
            if ($Mode -eq 'Pull') {
                $plans.Add([pscustomobject]@{ Key=$key; Source=(Join-Path $OneDriveSkillsRoot $key); Destination=(Join-Path $LocalSkillsRoot $key); Hash=$remoteHash; Skill=$skillName })
            } else {
                $blockedSkills[$skillName] = $true
                $pending.Add("${key}: o OneDrive mudou desde a última sincronização; use Pull antes de publicar.")
            }
            continue
        }
        if ($remoteHash -eq $baseHash) {
            if ($Mode -eq 'Push') {
                $plans.Add([pscustomobject]@{ Key=$key; Source=(Join-Path $LocalSkillsRoot $key); Destination=(Join-Path $OneDriveSkillsRoot $key); Hash=$localHash; Skill=$skillName })
            } else {
                $blockedSkills[$skillName] = $true
                $pending.Add("${key}: a cópia local mudou desde a última sincronização; publique antes de puxar.")
            }
            continue
        }
        $blockedSkills[$skillName] = $true
        $pending.Add("${key}: o conteúdo mudou nos dois lados desde a última sincronização.")
    }
}

$plans = @($plans | Where-Object { !$blockedSkills.ContainsKey($_.Skill) })
if ($Mode -eq 'Status') {
    Write-Output "Comparação concluída para $env:COMPUTERNAME. Arquivos sem conflito que seriam atualizados em ${Mode}: $($plans.Count)."
    foreach ($item in $pending) { Write-Output "PENDENTE: $item" }
    return
}

$runStamp = [DateTime]::UtcNow.ToString('yyyyMMdd_HHmmss') + '_' + $env:COMPUTERNAME + '_' + $Mode.ToLowerInvariant()
$runBackup = Join-Path $HistoryRoot $runStamp
$destinationRoot = if ($Mode -eq 'Push') { $OneDriveSkillsRoot } else { $LocalSkillsRoot }
$sourceRoot = if ($Mode -eq 'Push') { $LocalSkillsRoot } else { $OneDriveSkillsRoot }
$skillsToBackup = @($plans | ForEach-Object { $_.Skill } | Sort-Object -Unique)
foreach ($skillName in $skillsToBackup) {
    $destinationPackage = Join-Path $destinationRoot $skillName
    if (Test-Path -LiteralPath $destinationPackage) {
        $backupPackage = Join-Path (Join-Path $runBackup $Mode.ToLowerInvariant()) $skillName
        New-Item -ItemType Directory -Path (Split-Path -Parent $backupPackage) -Force | Out-Null
        Copy-Item -LiteralPath $destinationPackage -Destination (Split-Path -Parent $backupPackage) -Recurse
    }
}

foreach ($item in $plans) {
    $currentSourceHash = (Get-FileHash -LiteralPath $item.Source -Algorithm SHA256).Hash
    if ($currentSourceHash -ne $item.Hash) { throw "'$($item.Source)' mudou durante a sincronização. Parei antes de copiar esse arquivo." }
    $parent = Split-Path -Parent $item.Destination
    if (!(Test-Path -LiteralPath $parent)) { New-Item -ItemType Directory -Path $parent -Force | Out-Null }
    Copy-Item -LiteralPath $item.Source -Destination $item.Destination -Force
    if ((Get-FileHash -LiteralPath $item.Destination -Algorithm SHA256).Hash -ne $item.Hash) { throw "A verificação após a cópia falhou para '$($item.Key)'. O backup anterior foi preservado." }
}

$localAfter = Get-Manifest $LocalSkillsRoot
$remoteAfter = Get-Manifest $OneDriveSkillsRoot
$newBaseline = @{}
$postKeys = @($baseline.Keys + $localAfter.Keys + $remoteAfter.Keys | Sort-Object -Unique)
foreach ($key in $postKeys) {
    $skillName = Get-FileSkillName $key
    if ($blockedSkills.ContainsKey($skillName)) {
        if ($baseline.ContainsKey($key)) { $newBaseline[$key] = $baseline[$key] }
        continue
    }
    $localPresent = Get-Presence $localAfter $key
    $remotePresent = Get-Presence $remoteAfter $key
    if ($localPresent -and $remotePresent -and $localAfter[$key] -eq $remoteAfter[$key]) {
        $newBaseline[$key] = $localAfter[$key]
    } elseif ($baseline.ContainsKey($key)) {
        $newBaseline[$key] = $baseline[$key]
    }
}

$linkWarnings = [Collections.Generic.List[string]]::new()
if (!(Test-Path -LiteralPath $AgentSkillsRoot)) { New-Item -ItemType Directory -Path $AgentSkillsRoot -Force | Out-Null }
$agentRootItem = Get-Item -LiteralPath $AgentSkillsRoot -Force
if ($agentRootItem.LinkType) {
    if ([string]$agentRootItem.Target -ne $LocalSkillsRoot) { $linkWarnings.Add("A raiz de descoberta já aponta para '$($agentRootItem.Target)'; não alterei essa raiz.") }
} else {
    foreach ($skillName in @(Get-ChildItem -LiteralPath $LocalSkillsRoot -Directory -Force | Where-Object { Test-Path -LiteralPath (Join-Path $_.FullName 'SKILL.md') } | Select-Object -ExpandProperty Name)) {
        $agentPath = Join-Path $AgentSkillsRoot $skillName
        $localPackage = Join-Path $LocalSkillsRoot $skillName
        if (!(Test-Path -LiteralPath $agentPath)) {
            New-Item -ItemType Junction -Path $agentPath -Target $localPackage | Out-Null
        } else {
            $existing = Get-Item -LiteralPath $agentPath -Force
            if ($existing.LinkType -eq 'Junction' -and [string]$existing.Target -eq $localPackage) { continue }
            if (Test-SameTree $agentPath $localPackage) {
                $agentBackup = Join-Path (Join-Path $runBackup '_agent-links') $skillName
                New-Item -ItemType Directory -Path (Split-Path -Parent $agentBackup) -Force | Out-Null
                if ($existing.LinkType) { Remove-Item -LiteralPath $agentPath }
                else { Move-Item -LiteralPath $agentPath -Destination (Split-Path -Parent $agentBackup) }
                New-Item -ItemType Junction -Path $agentPath -Target $localPackage | Out-Null
            } else {
                $linkWarnings.Add("A referência '$agentPath' tem outro conteúdo ou destino; não a substituí.")
            }
        }
    }
}

$baselineChanged = !$hasBaseline -or !(Test-SameMap $newBaseline $baseline)
if ($plans.Count -gt 0 -or $baselineChanged) { Write-State $newBaseline $runBackup }
Write-Output "Modo $Mode concluído em $env:COMPUTERNAME. Arquivos copiados: $($plans.Count)."
if ($skillsToBackup.Count -gt 0) { Write-Output "Cópias anteriores guardadas em: $runBackup" }
foreach ($item in $pending) { Write-Output "PENDENTE: $item" }
foreach ($warning in $linkWarnings) { Write-Output "REFERÊNCIA: $warning" }
if ($pending.Count -eq 0 -and $plans.Count -eq 0) { Write-Output 'As duas bibliotecas já estão alinhadas; nenhuma cópia foi necessária.' }
