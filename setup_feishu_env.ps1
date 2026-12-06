# 飞书环境变量设置脚本（安全版：交互输入，不内嵌凭证）

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  飞书环境变量配置工具" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

$appId = Read-Host "请输入 App ID（格式 cli_...）"
$secretSecure = Read-Host "请输入 App Secret" -AsSecureString

$env:FEISHU_APP_ID = $appId
$env:FEISHU_APP_SECRET = [System.Net.NetworkCredential]::new("", $secretSecure).Password

Write-Host "✅ 环境变量已设置（当前会话）" -ForegroundColor Green
Write-Host ""
Write-Host "已设置的变量：" -ForegroundColor Yellow
Write-Host "  FEISHU_APP_ID = $env:FEISHU_APP_ID" -ForegroundColor White
Write-Host "  FEISHU_APP_SECRET = 已设置（不回显）" -ForegroundColor White
Write-Host ""
Write-Host "⚠️ 注意：这些环境变量仅在当前 PowerShell 会话中有效" -ForegroundColor Yellow
Write-Host ""
Write-Host "如果要永久设置环境变量，请运行：" -ForegroundColor Yellow
Write-Host "  [System.Environment]::SetEnvironmentVariable('FEISHU_APP_ID', \$env:FEISHU_APP_ID, 'User')" -ForegroundColor Gray
Write-Host "  [System.Environment]::SetEnvironmentVariable('FEISHU_APP_SECRET', \$env:FEISHU_APP_SECRET, 'User')" -ForegroundColor Gray
Write-Host ""
Write-Host "现在可以运行上传脚本：" -ForegroundColor Cyan
Write-Host "  python upload_to_feishu.py" -ForegroundColor White
Write-Host ""
