import json, os, platform, sys

names = sys.argv[1:] or ["dunia"]
note = sys.stdin.read() if not sys.stdin.isatty() else ""
greeting = f"Halo, {', '.join(names)}! Salam dari sandbox skill-runner."
print(greeting)
if note:
    print(f"Catatan dari stdin ({len(note)} karakter): {note[:200]}")

out = os.environ.get("OUT_DIR", "/out")
with open(os.path.join(out, "salam.txt"), "w", encoding="utf-8") as f:
    f.write(greeting + "\n")
with open(os.path.join(out, "info.json"), "w", encoding="utf-8") as f:
    json.dump({"names": names, "stdin_chars": len(note), "python": platform.python_version()}, f, ensure_ascii=False)
print("Berkas ditulis: salam.txt, info.json")
