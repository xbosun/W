"""
Project File Type Catalog
Maps all file types to recommended locations
"""

# ===============================
# PROJE DOSYA TÜRLERİ VE KONUM TABLOSU
# ===============================

FILE_TYPES = """
╔══════════════════════════════════════════════════════════════════════════════╗
║                        PROJE DOSYA TÜRLERİ VE KONUMLARI                        ║
╠══════════════════════════════════════════════════════════════════════════════╣
║                                                                              ║
║  TÜR              │ BULUNMASI GEREKEN YER           │ MEVCUT SAYI        ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  Python (.py)     │ core/, chat/, dashboard/,        │ 369                ║
║                   │ widgets/, plugins/, tools/,      │                    ║
║                   │ commands/, maintenance/           │                    ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  JSON             │ config/ (yapılandırma)            │ 72                 ║
║                   │ user_data/ (veri)                │                    ║
║                   │ chat/intent_data/ (NLP)           │                    ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  Database (.db)   │ user_data/                        │ 7                  ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  Excel (.xlsx)    │ data/ veya user_data/             │ 2-3                ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  CSV              │ data/                            │ 1                  ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  Config           │ config/ (toml, ini, yaml)          │ 2                  ║
║  (.toml, .ini)    │                                  │                    ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  Doc              │ docs/ veya root (README)         │ 18                 ║
║  (.md, .txt)      │                                  │                    ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  Image (.png)    │ assets/ veya data/                │ 1                  ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  Script (.bat)    │ scripts/ veya root                 │ ~2                 ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  Other            │ Çeşitli                          │ ~36                ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

# ===============================
# ÖNERİLEN KLASÖR YAPISI
# ===============================

RECOMMENDED_STRUCTURE = """
ÖNERİLEN KLASÖR YAPISI:
=======================

W/                          (Proje Kök)
├── config/                 # Tüm yapılandırma dosyaları
│   ├── app.json           # Ana uygulama ayarları
│   ├── theme.json         # Tema ayarları
│   ├── maintenance.json   # Bakım ayarları
│   ├── plugins.json       # Eklenti ayarları
│   └── chat/              # Chat NLP yapılandırma
│       ├── intents/       # Intent dosyaları
│       ├── moods.json
│       └── greetings.json
│
├── data/                   # Uygulama verileri (Excel, CSV)
│   ├── All_Commands_*.xlsx
│   └── All_Commands_Export.csv
│
├── user_data/              # Kullanıcı verileri (üretilen)
│   ├── *.db               # SQLite veritabanları
│   ├── profile_*.json     # Profil verileri
│   ├── notes.json
│   └── analytics/
│
├── assets/                 # Medya dosyaları
│   ├── images/
│   └── icons/
│
├── docs/                   # Proje dokümantasyonu
│   ├── ARCHITECTURE.md
│   └── TRAINING_SCENARIOS.md
│
├── core/                   # Çekirdek kod (Python)
├── chat/                   # Chat sistemi (Python)
├── dashboard/             # UI (Python)
├── plugins/               # Eklentiler (Python)
├── tools/                 # Araçlar (Python)
├── commands/              # Komut sistemi (Python)
├── maintenance/          # Bakım (Python)
└── tests/                  # Testler (Python)
"""

# ===============================
# MEVCUT DURUM ANALİZİ
# ===============================

CURRENT_ISSUES = """
MEVCUT SORUNLAR:
===============

1. Kök dizinde çok fazla dosya var (config.json, theme_config.json, .maintenance_config.json)
2. JSON dosyaları dağınık:
   - chat/intent_data/ (60+ dosya)
   - chat/data/intents/ 
   - user_data/
   - config/
   - kök dizin
3. Excel dosyaları kök dizinde (All_Commands_*.xlsx)
4. Database dosyaları kök dizinde (chat_*.db, user_*.db)
5. Dokümantasyon dosyaları kök dizinde (18 .md dosyası)
6. Bazı config dosyaları gizli olarak başlıyor (.maintenance_config.json)
"""

if __name__ == "__main__":
    print(FILE_TYPES)
    print(RECOMMENDED_STRUCTURE)
    print(CURRENT_ISSUES)