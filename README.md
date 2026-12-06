# adahabercisi-kartlar

adahabercisi. Instagram hesabı için otomatik üretilen haber kartları.
Kartlar `kartlar/YYYY-MM-DD/` altında durur; Buffer görselleri buradan alır:
`https://raw.githubusercontent.com/murategedemirel/adahabercisi-kartlar/main/kartlar/YYYY-MM-DD/<ad>.jpg`

Üretici: `python3 tools/render.py kartlar.json` (Playwright + Chrome). Alanlar için `tools/ornek.json`'a bakın.
Kurallar: adahabercisi Haber Yazım Rehberi (özet kendi cümlelerimizle, alıntı aynen, kaynak her kartta, fotoğrafsız kart).
