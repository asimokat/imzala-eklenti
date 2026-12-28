# -*- coding: utf-8 -*-
"""Paketin kendi içindeki tutarlılığını denetler; hata varsa çıkış kodu 1'dir.

Kullanım: python .github/scripts/tutarlilik_denetle.py [--canli] [paket klasörü]
  --canli  yalnız araclar.txt ile sunucunun canlı araç listesini karşılaştırır.
"""
import json
import os
import re
import subprocess
import sys
import tempfile
import urllib.request
import xml.etree.ElementTree as ET
import zipfile

import yaml

BURASI = os.path.dirname(os.path.abspath(__file__))
KART = "https://mcp.imzala.net/.well-known/mcp/server-card.json"
MANIFESTLER = ("plugin.json", ".cursor-plugin/plugin.json", ".codex-plugin/plugin.json",
               ".antigravity-plugin/plugin.json", "gemini-extension.json", "kimi.plugin.json")
METIN = (".md", ".mdc", ".json", ".yml", ".yaml", ".toml", ".ps1", ".sh", ".py", ".txt")
BOM = b"\xef\xbb\xbf"
UZUN_TIRE = "\u2014"
# Uzun tirenin henüz temizlenmediği dosyalar ve izin verilen satır sayısı. Sayı yalnız azalır.
TIRE_BEKLEYEN = {
    "README.md": 1, "llms-install.md": 1, "rules/AGENTS.md": 1, "rules/imzala.mdc": 2,
    "deepseek-harness/AGENTS.md": 1, "dev.kiro/INSTRUCTIONS.md": 1,
    "skills/arabuluculuk-iscilik/SKILL.md": 1, "skills/buro-profili/SKILL.md": 1,
    "skills/ceza-ve-infaz/SKILL.md": 1, "skills/dilekce-yazimi/SKILL.md": 3,
    "skills/get-started/SKILL.md": 1, "skills/marka-patent-fshhm/SKILL.md": 3,
    "skills/sozlesme-inceleme/SKILL.md": 3,
}

hatalar = []


def hata(yol, ileti):
    hatalar.append("%s: %s" % (yol, ileti))


def liste(ad):
    with open(os.path.join(BURASI, ad), encoding="utf-8") as f:
        return [s.strip() for s in f if s.strip()]


def dosyalar(kok):
    for klasor, altlar, adlar in os.walk(kok):
        altlar[:] = [a for a in altlar if a not in (".git", "__pycache__")]
        if os.path.abspath(klasor) == os.path.abspath(kok) and "hermes" in altlar:
            altlar.remove("hermes")
        for ad in adlar:
            yield os.path.relpath(os.path.join(klasor, ad), kok).replace(os.sep, "/")


def onbilgi(metin):
    m = re.match(r"---\n(.*?)\n---\n(.*)", metin, re.S)
    return (yaml.safe_load(m.group(1)), m.group(2)) if m else ({}, metin)


def fark(yol, ne, bulunan, beklenen):
    eksik, fazla = sorted(set(beklenen) - set(bulunan)), sorted(set(bulunan) - set(beklenen))
    if eksik or fazla:
        hata(yol, "%s; eksik: %s, fazla: %s" % (ne, eksik, fazla))


def denetle(kok):
    araclar, modlar = liste("araclar.txt"), liste("hesap-modlari.txt")
    metinler, veriler = {}, {}

    for yol in sorted(dosyalar(kok)):
        if not yol.endswith(METIN):
            continue
        with open(os.path.join(kok, yol), "rb") as f:
            ham = f.read()
        if ham.startswith(BOM + BOM):
            hata(yol, "çift BOM; PowerShell ilk satırı komut sanır")
        elif ham.startswith(BOM) and not yol.endswith(".ps1"):
            hata(yol, "BOM olmamalı")
        elif yol.endswith(".ps1") and not ham.startswith(BOM):
            hata(yol, "BOM yok; Windows PowerShell 5.1 Türkçe harfleri bozar")
        if yol.endswith(".sh") and b"\r" in ham:
            hata(yol, "satır sonu LF olmalı")
        try:
            metin = metinler[yol] = ham.lstrip(BOM).decode("utf-8").replace("\r\n", "\n")
            if yol.endswith(".json"):
                veriler[yol] = json.loads(metin)
            elif yol.endswith((".yml", ".yaml")):
                # !!js gibi uygulamaya özel etiketler sözdizimi hatası değildir
                yaml.compose(metin)
        except (ValueError, yaml.YAMLError) as e:
            hata(yol, "ayrıştırılamadı: %s" % " ".join(str(e).split()))

    surumler = {y: veriler[y].get("version") for y in MANIFESTLER if y in veriler}
    if len(set(surumler.values())) != 1:
        hata("manifestler", "sürümler farklı: %s" % surumler)
    if surumler and "CHANGELOG.md" in metinler and "## %s" % surumler["plugin.json"] not in metinler["CHANGELOG.md"]:
        hata("CHANGELOG.md", "%s sürümünün başlığı yok" % surumler["plugin.json"])

    beceriler = [y for y in metinler if re.match(r"skills/[^/]+/SKILL\.md$", y)]
    ajanlar = [y for y in metinler if re.match(r"agents/[^/]+\.md$", y)]
    sayilar = [
        (r"\b(\d+) (?:MCP )?(?:alet|ara[cç]|tools?\b)", len(araclar)),
        (r"\b(\d+)-tool\b", len(araclar)),
        (r"\b(\d+) (?:of \d+ )?(?:`skills/`|becerinin|beceriyi|beceri\b|Turkish legal skills|skills\b|Bundled Skills)", len(beceriler)),
        (r"\b(\d+)-skill\b", len(beceriler)),
        (r"\b(\d+) (?:uzman )?(?:alt-ajan|agents?\b)", len(ajanlar)),
    ]
    for yol, metin in metinler.items():
        if yol.startswith(".github/") or yol == "CHANGELOG.md":
            continue
        for no, satir in enumerate(metin.split("\n"), 1):
            for m in re.finditer(r"\b(\d+) of (\d+) tools", satir):
                if (int(m.group(1)), int(m.group(2))) != (len(araclar) - 1, len(araclar)):
                    hata("%s:%d" % (yol, no), "'%s'" % m.group(0))
            satir = re.sub(r"\b\d+ of \d+ tools", "", satir)
            for desen, dogru in sayilar:
                for m in re.finditer(desen, satir, re.I):
                    if int(m.group(1)) != dogru:
                        hata("%s:%d" % (yol, no), "'%s' yazıyor, doğrusu %d" % (m.group(0), dogru))
            for m in re.finditer(r"hukuk_hesapla`? \(((?:`\w+`(?:, | · | / | ve )?)+)", satir):
                for mod in re.findall(r"\w+", m.group(1)):
                    if mod not in modlar and mod != "ve":
                        hata("%s:%d" % (yol, no), "hukuk_hesapla modu yok: %s" % mod)
        tire = sum(UZUN_TIRE in s for s in metin.split("\n"))
        if tire > TIRE_BEKLEYEN.get(yol, 0) and not yol.endswith(".py"):
            hata(yol, "uzun tireli satır %d, izin verilen %d" % (tire, TIRE_BEKLEYEN.get(yol, 0)))

    for yol in beceriler + ajanlar:
        bilgi, _ = onbilgi(metinler[yol])
        ad = yol.split("/")[1].replace(".md", "")
        if bilgi.get("name") != ad:
            hata(yol, "name '%s', klasör ya da dosya adı '%s'" % (bilgi.get("name"), ad))
        if not 20 <= len(bilgi.get("description") or "") <= 1024:
            hata(yol, "description 20 ile 1024 karakter arasında olmalı")
        if yol in ajanlar and bilgi.get("readonly") is not True:
            hata(yol, "readonly: true yok")

    kural = metinler.get("rules/AGENTS.md", "")
    baslik = next((s for s in kural.split("\n") if "aleti" in s and "`abonelik_karti`" in s), "")
    fark("rules/AGENTS.md", "araç listesi", [a for a in re.findall(r"`(\w+)`", baslik) if a in araclar or "_" in a], araclar)
    fark("README.md", "araç tablosu", re.findall(r"^\| `(\w+)` \|.*\| [^|]+ \|$", metinler.get("README.md", ""), re.M), araclar)
    adlar = [y.split("/")[1] for y in beceriler]
    for yol in ("rules/AGENTS.md", "README.md", "llms-install.md", "skills/turk-hukuku-once-imzala/SKILL.md"):
        for ad in adlar:
            if "`%s`" % ad not in metinler.get(yol, "") and "/%s/" % ad not in yol:
                hata(yol, "beceri listesinde yok: %s" % ad)

    for yol in metinler:
        if yol.startswith("rules/") and yol.endswith(".mdc") and onbilgi(metinler[yol])[1].strip() != kural.strip():
            hata(yol, "gövde rules/AGENTS.md ile aynı değil")
    for yol in ("deepseek-harness/AGENTS.md", "dev.kiro/INSTRUCTIONS.md"):
        if yol in metinler and kural.strip() not in metinler[yol]:
            hata(yol, "rules/AGENTS.md metnini içermiyor")

    def yol_var(kaynak, hedef):
        if not os.path.exists(os.path.join(kok, hedef)):
            hata(kaynak, "gösterdiği yol yok: %s" % hedef)

    def gez(kaynak, deger):
        if isinstance(deger, dict):
            for v in deger.values():
                gez(kaynak, v)
        elif isinstance(deger, list):
            for v in deger:
                gez(kaynak, v)
        elif isinstance(deger, str) and re.match(r"(\./|assets/|rules/)[\w./-]*$", deger):
            yol_var(kaynak, deger)

    for yol in MANIFESTLER:
        gez(yol, veriler.get(yol, {}))
    for yol in ("README.md", "SECURITY.md", "llms-install.md"):
        for hedef in re.findall(r"(?:skills|deepseek-harness|rules|agents)[/\\][\w./\\-]*\.(?:py|ps1|sh|mdc|md|yml)\b", metinler.get(yol, "")):
            yol_var(yol, hedef.replace("\\", "/"))

    betikler(kok, [y for y in metinler if re.match(r"skills/.*\.py$", y)], metinler)


def betikler(kok, yollar, metinler):
    for yol in yollar:
        try:
            compile(metinler[yol], yol, "exec")
        except SyntaxError as e:
            hata(yol, "derlenmedi: %s" % e)

    def calistir(betik, *arglar):
        r = subprocess.run([sys.executable, "-B", os.path.join(kok, betik)] + list(arglar),
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        if r.returncode:
            hata(betik, "çalışmadı: %s" % r.stdout.decode("utf-8", "replace")[-300:])
        return r.returncode == 0

    with tempfile.TemporaryDirectory() as gecici:
        def y(ad):
            return os.path.join(gecici, ad)
        with open(y("a.md"), "w", encoding="utf-8") as f:
            f.write("# BAŞLIK\n\n**KONU:** Örnek ]]> metin.\n\n1. Birinci *italik* paragraf.\n2. İkinci paragraf.\n")
        if calistir("skills/dilekce-yazimi/scripts/md2udf.py", y("a.md"), y("a.udf")):
            with zipfile.ZipFile(y("a.udf")) as z:
                agac = ET.fromstring(z.read("content.xml"))
            metin, yer = agac.findtext("content"), 0
            for c in agac.iter("content"):
                if c.get("length"):
                    if int(c.get("startOffset")) != yer:
                        hata("md2udf.py", "offset %s, beklenen %d" % (c.get("startOffset"), yer))
                    yer = int(c.get("startOffset")) + int(c.get("length"))
            if yer != len(metin) or metin.count("\n") != 4:
                hata("md2udf.py", "UDF metni beklenen gibi değil: %d / %d" % (yer, len(metin)))
        with open(y("r.json"), "w", encoding="utf-8") as f:
            json.dump([{"hedef": "Madde 1. Eski metin.", "yeni": "Madde 1. Yeni metin.", "yorum": "[SARI] Örnek"}], f)
        if calistir("skills/sozlesme-inceleme/scripts/docx_redline.py", "--yeni-docx", y("r.json"), y("r.docx")):
            with open(y("r2.json"), "w", encoding="utf-8") as f:
                json.dump([{"hedef": "Madde 1.", "yeni": "Madde 1/A."}], f)
            if calistir("skills/sozlesme-inceleme/scripts/docx_redline.py", y("r.docx"), y("r2.json"), y("s.docx")):
                with zipfile.ZipFile(y("s.docx")) as z:
                    xml = z.read("word/document.xml").decode("utf-8")
                if xml.count("<w:ins ") != 2 or xml.count("<w:del ") != 2 or "metin." not in xml:
                    hata("docx_redline.py", "beklenen iki ekleme ve iki silme bulunamadı")


def canli():
    istek = urllib.request.Request(KART, headers={"User-Agent": "eklenti-tutarlilik-denetimi"})
    with urllib.request.urlopen(istek, timeout=30) as r:
        kart = json.load(r)
    fark("araclar.txt", "canlı sunucuyla fark", liste("araclar.txt"), [t["name"] for t in kart["tools"]])


def main(argv):
    for akis in (sys.stdout, sys.stderr):
        if hasattr(akis, "reconfigure"):
            akis.reconfigure(encoding="utf-8")
    yollar = [a for a in argv if not a.startswith("--")]
    if "--canli" in argv:
        canli()
    else:
        denetle(os.path.abspath(yollar[0] if yollar else os.path.join(BURASI, "..", "..")))
    for h in hatalar:
        print("HATA " + h)
    print("%d hata" % len(hatalar))
    return 1 if hatalar else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
