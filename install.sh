#!/data/data/com.termux/files/usr/bin/bash
set -e

echo "[*] updating termux..."
pkg update -y && pkg upgrade -y

echo "[*] installing system deps..."
pkg install -y python python-pip git ca-certificates openssl libffi clang build-essential

echo "[*] syncing python-pip via pkg..."
pkg upgrade -y python-pip || pkg install -y python-pip

echo "[*] clearing pip cache..."
pip cache purge || true

echo "[*] installing python requirements..."
export PIP_BREAK_SYSTEM_PACKAGES=1

if ! pip install --no-cache-dir "aiohttp>=3.9" "aiohttp-socks>=0.8" "python-socks[asyncio]>=2.4" "h2>=4.1"; then
    echo "[!] native build failed, retrying aiohttp without C extensions..."
    AIOHTTP_NO_EXTENSIONS=1 pip install --no-cache-dir "aiohttp>=3.9"
    pip install --no-cache-dir "aiohttp-socks>=0.8" "python-socks[asyncio]>=2.4" "h2>=4.1"
fi

echo "[+] setup complete. run: python main.py"
