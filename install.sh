#!/data/data/com.termux/files/usr/bin/bash
echo "[*] updating termux..."
pkg update -y -q 2>/dev/null
echo "[*] installing python..."
pkg install python -y -q 2>/dev/null
echo "[*] installing pip deps (httpx + http2 support)..."
pip install -r requirements.txt --break-system-packages -q 2>/dev/null
echo "[*] done — run: python main.py"
