---
name: skill-hello
description: Skill uji untuk sandbox skill-runner AI Routerku. Menyapa nama yang diberikan dan menulis satu berkas hasil.
---

# skill-hello

Skill uji ujung-ke-ujung untuk sandbox skill-runner (tanpa internet).

## Skrip
- `scripts/hello.py NAMA...` — mencetak salam, membaca teks dari stdin (opsional), lalu menulis
  `/out/salam.txt` dan `/out/info.json`.
- `scripts/hello.js NAMA` — salam versi Node.
- `scripts/hello.sh NAMA` — salam versi shell.

Contoh: jalankan `scripts/hello.py` dengan args `["Indra"]` dan stdin `"catatan"`.
