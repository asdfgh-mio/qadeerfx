#!/usr/bin/env python3
# main.py — qadeerfx entry: link + mode, then full run

import sys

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

    print("\n[1] thread engine     (v1 — simple)")
    print("[2] async HTTP/2      (v2 — single process, multiplexed)")
    print("[3] port/service scan (recon only)")
    print("[4] heavyhit          (v3 — multi-process, hits expensive endpoints: upload/connect/api)")
    mode = input("mode [1/2/3/4] > ").strip() or "1"

    if mode == "3":
        from core.portscan import scan
        scan(url)
        return

    if mode == "2":
        from core.engine2 import run
        run(url)
        return

    if mode == "4":
        from core.heavyhit import run
        workers_in = input("processes [blank=auto/cpu count] > ").strip()
        conc_in = input("concurrency per process [default 40] > ").strip()
        size_in = input("fake upload size KB [default 300] > ").strip()

        workers = int(workers_in) if workers_in else None
        concurrency = int(conc_in) if conc_in else 40
        size_kb = int(size_in) if size_in else 300

        run(url, workers=workers, concurrency_per_worker=concurrency, upload_size_kb=size_kb)
        return

    from core.engine import run
    run(url)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n[!] exited")
        sys.exit(0)
