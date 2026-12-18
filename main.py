#!/usr/bin/env python3
# main.py — qadeerfx entry point: asks link, runs full attack, nothing else

import sys
from core.engine import run

def main():
    print(r"""
  ___  ___  ___  ___  ___  ___  _  _  ___  _  _
 | _ \/ _ \| _ \| __|| __|| __|| \| || __|| \| |
 |   / (_) |  _/| _| | _| | _| | .` || _| | .` |
 |_|_\\__\_|_|  |___||___||_|  |_|\_||_|  |_|\_|
      qadeerfx  |  own-infra load testing
""")
    url = input("site link > ").strip()
    if not url:
        print("[!] link do yaar.")
        sys.exit(1)
    run(url)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n[!] exited")
        sys.exit(0)
