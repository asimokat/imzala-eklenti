# imzala.net içtihat arşivini DeepSeek Harness'a ekler.
#   1) Profilin cordis.patch.yml dosyasına imzala MCP girdisini ekler; önce yedek alır.
#   2) skills/ altındaki bütün becerileri imzala- önekiyle ~/.dsh/skills altına kopyalar.
#   3) Kısa çalışma kurallarını ~/.dsh/AGENTS.md içine işaretli bir bölüm olarak yazar.
#   4) IMZALA_ANAHTAR tanımlı değilse anahtarı gizli olarak sorar; boş geçilebilir.
#      -AnahtarYenile: tanımlı olsa da yeni anahtarı sorar (anahtar değiştirildiğinde).
# Yeniden çalıştırmak güvenlidir: yama ikinci kez eklenmez, kurallar bölümü yenilenir.
# Kullanım: powershell -ExecutionPolicy Bypass -File kur.ps1 [-Profil desktop] [-AnahtarSorma | -AnahtarYenile]
param([string]$Profil = 'desktop', [switch]$AnahtarSorma, [switch]$AnahtarYenile)
$ErrorActionPreference = 'Stop'
$utf8 = New-Object System.Text.UTF8Encoding $false
$burasi = Split-Path -Parent $MyInvocation.MyCommand.Path
$depo = Split-Path -Parent $burasi
$dsh = if ($env:DSH_HOME) { $env:DSH_HOME } else { Join-Path $HOME '.dsh' }
$damga = Get-Date -Format 'yyyyMMdd-HHmmss'

function Oku([string]$yol) { [IO.File]::ReadAllText($yol, $utf8) }
function Yaz([string]$yol, [string]$metin) { [IO.File]::WriteAllText($yol, $metin, $utf8) }

# 1) MCP yaması
$yama = Join-Path $dsh "profiles\$Profil\cordis.patch.yml"
if (-not (Test-Path $yama)) { throw "Bulunamadı: $yama. DeepSeek Harness'ı bir kez açıp kapatın, sonra yeniden deneyin." }
$metin = Oku $yama
$sat = if ($metin.Contains("`r`n")) { "`r`n" } else { "`n" }
$lf = $metin -replace "`r`n", "`n"
# Önceki imzala girdisini (eski düz biçim ya da insert biçimi, başındaki imzala yorumlarıyla) çıkar, güncelini ekle.
$eski = '(?m)^(?:#[^\n]*(?:imzala|IMZALA|Yama katman)[^\n]*\n)*- (?:insert:\n[ \t]+- )?id: mcp-imzala[ \t]*\n(?:[ \t]+[^\n]*(?:\n|$))*'
$govde = ([regex]::Replace($lf, $eski, '')).TrimEnd("`n")
$parca = (Oku (Join-Path $burasi 'cordis.patch.yml')) -replace "`r`n", "`n"
$yeni = $(if ($govde.Length) { $govde + "`n" } else { '' }) + $parca
if (-not $yeni.EndsWith("`n")) { $yeni += "`n" }
if ($yeni -eq $lf) {
  Write-Host 'MCP yaması zaten güncel; dokunulmadı.'
} else {
  Copy-Item $yama "$yama.yedek-$damga"
  Yaz $yama ($yeni -replace "`n", $sat)
  Write-Host "MCP yaması yazıldı. Yedek: $yama.yedek-$damga"
}

# 2) Skill'ler (hepsi imzala- önekiyle; aynı adlı başka becerinin üzerine yazılmaz)
$skillKok = Join-Path $dsh 'skills'
New-Item -ItemType Directory -Force -Path $skillKok | Out-Null
$skillKaynak = Join-Path $depo 'skills'
foreach ($dizin in Get-ChildItem -Path $skillKaynak -Directory) {
  $s = $dizin.Name
  $hedef = Join-Path $skillKok "imzala-$s"
  if (Test-Path $hedef) { Remove-Item $hedef -Recurse -Force }
  Copy-Item $dizin.FullName $hedef -Recurse
  # Becerilerin birbirine verdiği göreli yol, önekli klasör adına uyar
  $md = Join-Path $hedef 'SKILL.md'
  $icerik = Oku $md
  $uyarli = $icerik -replace '/\.\./(?=[a-z])', '/../imzala-'
  if ($uyarli -ne $icerik) { Yaz $md $uyarli }
  # 1.3.0 ve öncesinin öneksiz kopyası; yalnız imzala.net becerisiyse kaldırılır
  $onceki = Join-Path $skillKok $s
  $oncekiMd = Join-Path $onceki 'SKILL.md'
  if ((Test-Path $oncekiMd) -and (Oku $oncekiMd).Contains('imzala.net')) { Remove-Item $onceki -Recurse -Force }
}
Write-Host "Skill'ler kopyalandı ($((Get-ChildItem -Path $skillKaynak -Directory).Count) adet): $skillKok"

# 3) Çalışma kuralları (işaretler arasındaki bölüm her çalıştırmada yenilenir)
$agents = Join-Path $dsh 'AGENTS.md'
$bas = '<!-- imzala:baslangic -->'
$son = '<!-- imzala:bitis -->'
$bolum = "$bas`n" + ((Oku (Join-Path $burasi 'AGENTS.md')) -replace "`r`n", "`n").TrimEnd() + "`n$son`n"
if (Test-Path $agents) {
  $eski = Oku $agents
  $i = $eski.IndexOf($bas)
  $j = $eski.IndexOf($son)
  if ($i -ge 0 -and $j -gt $i) {
    $kalan = $eski.Substring($j + $son.Length).TrimStart("`r", "`n")
    $yeni = $eski.Substring(0, $i) + $bolum + $kalan
  } else {
    $yeni = $eski.TrimEnd() + "`n`n" + $bolum
  }
  if ($yeni -ne $eski) {
    Copy-Item $agents "$agents.yedek-$damga"
    Yaz $agents $yeni
  }
} else {
  Yaz $agents $bolum
}
Write-Host "Çalışma kuralları güncel: $agents"

# 4) Anahtar
if ([Environment]::GetEnvironmentVariable('IMZALA_ANAHTAR', 'User') -and -not $AnahtarYenile) {
  Write-Host 'IMZALA_ANAHTAR tanımlı. Anahtarı değiştirdiyseniz betiği -AnahtarYenile ile çalıştırın.'
} elseif ($AnahtarSorma) {
  Write-Host 'IMZALA_ANAHTAR tanımlı değil. Anahtarı https://mcp.imzala.net/anahtar adresinden alıp kullanıcı ortam değişkeni olarak tanımlayın.'
} else {
  $gizli = Read-Host 'imzala anahtarınızı yapıştırın (imz_ ile başlar; boş geçebilirsiniz)' -AsSecureString
  $a = [Runtime.InteropServices.Marshal]::PtrToStringAuto([Runtime.InteropServices.Marshal]::SecureStringToBSTR($gizli))
  if ($a) {
    [Environment]::SetEnvironmentVariable('IMZALA_ANAHTAR', $a.Trim(), 'User')
    Write-Host 'IMZALA_ANAHTAR kaydedildi.'
  } else {
    Write-Host 'Anahtar girilmedi; sonra tanımlayabilirsiniz.'
  }
}
Write-Host "Bitti. DeepSeek Harness'ı tamamen kapatıp yeniden açın; aletler mcp__imzala__ adıyla görünür."
