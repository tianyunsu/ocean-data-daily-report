# 飞书日报助手环境变量配置脚本（安全版：交互输入，不内嵌凭证）
# 凭证只写入当前会话环境变量，绝不写入仓库文件。

$appId = Read-Host "请输入 App ID（格式 cli_...）"
$secretSecure = Read-Host "请输入 App Secret" -AsSecureString
$folderToken = Read-Host "请输入 Folder Token（可空，直接回车跳过）"

$env:FEISHU_APP_ID = $appId
$env:FEISHU_APP_SECRET = [System.Net.NetworkCredential]::new("", $secretSecure).Password
if ($folderToken) { $env:FEISHU_FOLDER_TOKEN = $folderToken }

Write-Host "=== 飞书环境变量已设置 ===" -ForegroundColor Green
Write-Host "App ID: $env:FEISHU_APP_ID" -ForegroundColor Cyan
Write-Host "App Secret: 已设置（不回显）" -ForegroundColor Cyan
if ($env:FEISHU_FOLDER_TOKEN) { Write-Host "Folder Token: 已设置" -ForegroundColor Cyan }
Write-Host ""
Write-Host "提示：这些环境变量仅在当前 PowerShell 会话中有效" -ForegroundColor Yellow
Write-Host "如需永久设置，请用 [System.Environment]::SetEnvironmentVariable(..., 'User') 写入用户级变量" -ForegroundColor Yellow
