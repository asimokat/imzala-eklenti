#!/usr/bin/env bash
# imzala.net içtihat arşivini DeepSeek Harness'a ekler (macOS, Linux). Windows için: kur.ps1
#   1) Profilin cordis.patch.yml dosyasına imzala MCP girdisini ekler; önce yedek alır.
#   2) skills/ altındaki bütün becerileri imzala- önekiyle ~/.dsh/skills altına kopyalar.
#   3) Kısa çalışma kurallarını ~/.dsh/AGENTS.md içine işaretli bir bölüm olarak yazar.
# Anahtarı sormaz ve kaydetmez; IMZALA_ANAHTAR tanımlı değilse nasıl tanımlanacağını yazar.
# Yeniden çalıştırmak güvenlidir: yama ikinci kez eklenmez, kurallar bölümü yenilenir.
# Kullanım: bash deepseek-harness/kur.sh [profil]
set -euo pipefail

PROFIL="${1:-desktop}"
BURASI="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DEPO="$(cd "$BURASI/.." && pwd)"
DSH="${DSH_HOME:-$HOME/.dsh}"

PYTHON=""
for aday in python3 python; do
  if "$aday" -c 'import sys; sys.exit(sys.version_info < (3, 6))' >/dev/null 2>&1; then
    PYTHON="$aday"
    break
  fi
done
if [[ -z "$PYTHON" ]]; then
  echo "Python 3 bulunamadı. Kurup yeniden deneyin." >&2
  exit 1
fi

YAMA="$DSH/profiles/$PROFIL/cordis.patch.yml"
if [[ ! -f "$YAMA" ]]; then
  echo "Bulunamadı: $YAMA. DeepSeek Harness'ı bir kez açıp kapatın, sonra yeniden deneyin." >&2
  exit 1
fi

PYTHONIOENCODING=utf-8 "$PYTHON" - "$YAMA" "$BURASI" "$DEPO/skills" "$DSH" <<'PY'
import os, re, shutil, sys, time

yama, burasi, kaynak, dsh = sys.argv[1:5]
damga = time.strftime('%Y%m%d-%H%M%S')


def oku(yol):
    with open(yol, encoding='utf-8', newline='') as f:
        return f.read()


def yaz(yol, metin):
    with open(yol, 'w', encoding='utf-8', newline='') as f:
        f.write(metin)


def yenile(yol, eski, yeni):
    """Yalnız değişiklik varsa yedek alıp yazar."""
    if yeni == eski:
        return False
    shutil.copy2(yol, yol + '.yedek-' + damga)
    yaz(yol, yeni)
    return True


# 1) MCP yaması (silme deseni kur.ps1 ile aynıdır)
ham = oku(yama)
satir = '\r\n' if '\r\n' in ham else '\n'
desen = (r'(?m)^(?:#[^\n]*(?:imzala|IMZALA|Yama katman)[^\n]*\n)*'
         r'- (?:insert:\n[ \t]+- )?id: mcp-imzala[ \t]*\n(?:[ \t]+[^\n]*(?:\n|$))*')
govde = re.sub(desen, '', ham.replace('\r\n', '\n')).rstrip('\n')
parca = oku(os.path.join(burasi, 'cordis.patch.yml')).replace('\r\n', '\n').rstrip('\n') + '\n'
yeni = ((govde + '\n' if govde else '') + parca).replace('\n', satir)
if yenile(yama, ham, yeni):
    print('MCP yaması yazıldı. Yedek: %s.yedek-%s' % (yama, damga))
else:
    print('MCP yaması zaten güncel; dokunulmadı.')

# 2) Beceriler
kok = os.path.join(dsh, 'skills')
os.makedirs(kok, exist_ok=True)
adlar = sorted(a for a in os.listdir(kaynak) if os.path.isfile(os.path.join(kaynak, a, 'SKILL.md')))
for ad in adlar:
    hedef = os.path.join(kok, 'imzala-' + ad)
    if os.path.isdir(hedef):
        shutil.rmtree(hedef)
    shutil.copytree(os.path.join(kaynak, ad), hedef, ignore=shutil.ignore_patterns('__pycache__'))
    # Becerilerin birbirine verdiği göreli yol, önekli klasör adına uyar
    md = os.path.join(hedef, 'SKILL.md')
    icerik = oku(md)
    uyarli = re.sub(r'/\.\./(?=[a-z])', '/../imzala-', icerik)
    if uyarli != icerik:
        yaz(md, uyarli)
    # 1.3.0 ve öncesinin öneksiz kopyası; yalnız imzala.net becerisiyse kaldırılır
    onceki = os.path.join(kok, ad)
    onceki_md = os.path.join(onceki, 'SKILL.md')
    if os.path.isfile(onceki_md) and 'imzala.net' in oku(onceki_md):
        shutil.rmtree(onceki)
print('Beceriler kopyalandı (%d adet): %s' % (len(adlar), kok))

# 3) Çalışma kuralları (işaretler arasındaki bölüm her çalıştırmada yenilenir)
agents = os.path.join(dsh, 'AGENTS.md')
bas, son = '<!-- imzala:baslangic -->', '<!-- imzala:bitis -->'
bolum = bas + '\n' + oku(os.path.join(burasi, 'AGENTS.md')).replace('\r\n', '\n').rstrip() + '\n' + son + '\n'
if os.path.exists(agents):
    eski = oku(agents)
    i, j = eski.find(bas), eski.find(son)
    if i >= 0 and j > i:
        yeni = eski[:i] + bolum + eski[j + len(son):].lstrip('\r\n')
    else:
        yeni = eski.rstrip() + '\n\n' + bolum
    yenile(agents, eski, yeni)
else:
    yaz(agents, bolum)
print('Çalışma kuralları güncel: %s' % agents)
PY

if [[ -z "${IMZALA_ANAHTAR:-}" ]]; then
  echo "IMZALA_ANAHTAR tanımlı değil. Anahtarı https://mcp.imzala.net/anahtar adresinden alıp kabuk profilinizde (~/.zshrc ya da ~/.bashrc) export edin."
fi
echo "Bitti. DeepSeek Harness'ı tamamen kapatıp yeniden açın; aletler mcp__imzala__ adıyla görünür."
