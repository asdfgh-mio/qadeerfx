#!/data/data/com.termux/files/usr/bin/bash
set -e

echo "[*] updating termux..."
pkg update -y && pkg upgrade -y

echo "[*] installing system deps..."
pkg install -y python python-pip git ca-certificates openssl libffi clang build-essential

echo "[*] ensuring python-pip is current via pkg (NOT pip)..."
pkg upgrade -y python-pip || pkg install -y python-pip

echo "[*] clearing pip cache..."
pip cache purge || true

echo "[*] installing python requirements..."
pip install --no-cache-dir -r requirements.txt

echo "[+] setup complete. run: python main.py"
