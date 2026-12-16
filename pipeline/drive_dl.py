#!/usr/bin/env python3
"""Laedt oeffentliche Google-Drive-Ordner komplett herunter (auch grosse Dateien).

gdown listet nur die Dateien; geladen wird ueber den direkten Download-Endpunkt mit
Bestaetigung, damit grosse Videos (Virus-Scan-Hinweis) nicht scheitern.
Aufruf: python pipeline/drive_dl.py <zielordner> <ordner-link> [<ordner-link> ...]
"""
import subprocess
import time
import sys
from pathlib import Path

import gdown


def main(dest, urls):
    dest = Path(dest)
    for url in urls:
        try:
            files = gdown.download_folder(url, output=str(dest), skip_download=True, quiet=True)
        except Exception as e:  # noqa
            print(f"Ordner nicht lesbar: {url}: {e}")
            continue
        for f in files or []:
            out = Path(f.local_path)
            out.parent.mkdir(parents=True, exist_ok=True)
            if out.exists() and out.stat().st_size > 0:
                continue
            ok = False
            for attempt in range(4):
                link = f"https://drive.usercontent.google.com/download?id={f.id}&export=download&confirm=t"
                r = subprocess.run(["curl", "-sSL", "-w", "%{http_code}", "-o", str(out), link],
                                   capture_output=True, text=True)
                size = out.stat().st_size if out.exists() else 0
                head = out.read_bytes()[:300] if size else b""
                ok = r.returncode == 0 and r.stdout.strip() == "200" and size > 0 and b"<html" not in head.lower()
                if ok:
                    break
                print(f"  Versuch {attempt + 1}: http={r.stdout.strip()} rc={r.returncode} {r.stderr.strip()[:200]} "
                      f"{head[:200]!r}")
                time.sleep(20 * (attempt + 1))
            print(f"{'OK ' if ok else 'FEHLER'} {size / 1e6:8.1f} MB  {out}  (id {f.id})")
            if not ok and out.exists():
                out.unlink()
            time.sleep(3)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
