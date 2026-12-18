#!/data/data/com.termux/files/usr/bin/bash
# install.sh — qadeerfx setup
echo "[*] updating termux..."
pkg update -y -q 2>/dev/null
echo "[*] installing python..."
pkg install python -y -q 2>/dev/null
echo "[*] done — run: python main.py"
