[CmdletBinding()]
param(
    [string]$OneDriveSkillPath = 'C:\Users\Thiago\OneDrive - Qualificar TI\Codex\Skills\sincronizar-skills',
    [string]$LocalSkillsRoot = 'C:\Codex\Skills',
    [string]$AgentSkillsRoot = 'C:\Users\Thiago\.agents\skills'
)

$ErrorActionPreference = 'Stop'
$skillName = 'sincronizar-skills'
$localSkillPath = Join-Path $LocalSkillsRoot $skillName
$agentLinkPath = Join-Path $AgentSkillsRoot $skillName

if (!(Test-Path -LiteralPath (Join-Path $OneDriveSkillPath 'SKILL.md'))) {
    throw "Não encontrei a skill sincronizada em '$OneDriveSkillPath'. Aguarde o OneDrive concluir a sincronização."
}

function Get-TreeManifest([string]$Path) {
    $manifest = @{}
    Get-ChildItem -LiteralPath $Path -File -Recurse -Force | ForEach-Object {
        $relative = $_.FullName.Substring($Path.Length).TrimStart('\')
        $manifest[$relative] = (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash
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

if (!(Test-Path -LiteralPath $LocalSkillsRoot)) {
    New-Item -ItemType Directory -Path $LocalSkillsRoot -Force | Out-Null
}

if (!(Test-Path -LiteralPath $localSkillPath)) {
    Copy-Item -LiteralPath $OneDriveSkillPath -Destination $LocalSkillsRoot -Recurse
} elseif (!(Test-SameTree $OneDriveSkillPath $localSkillPath)) {
    throw "Já existe uma versão diferente em '$localSkillPath'. Nenhum arquivo foi substituído; compare as duas pastas antes de registrar."
}

if (!(Test-Path -LiteralPath $AgentSkillsRoot)) {
    New-Item -ItemType Directory -Path $AgentSkillsRoot -Force | Out-Null
}

if (!(Test-Path -LiteralPath $agentLinkPath)) {
    New-Item -ItemType Junction -Path $agentLinkPath -Target $localSkillPath | Out-Null
} else {
    $existing = Get-Item -LiteralPath $agentLinkPath -Force
    if ($existing.LinkType -eq 'Junction' -and [string]$existing.Target -eq $localSkillPath) {
        Write-Output 'A skill de sincronização já está registrada.'
        return
    }
    if (!(Test-SameTree $agentLinkPath $localSkillPath)) {
        throw "A referência '$agentLinkPath' já existe com conteúdo ou destino diferente. Nada foi alterado nela."
    }
    if ($existing.LinkType) {
        Remove-Item -LiteralPath $agentLinkPath
    } else {
        throw "Existe uma pasta física em '$agentLinkPath' com o mesmo conteúdo. Preserve-a ou mova-a manualmente antes de criar a referência."
    }
    New-Item -ItemType Junction -Path $agentLinkPath -Target $localSkillPath | Out-Null
}

Write-Output 'Skill registrada. Agora você pode pedir: Use $sincronizar-skills para puxar do OneDrive.'
