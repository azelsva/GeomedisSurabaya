# ==============================================================================
# GeoMedis Surabaya (Versi Ringkas FastAPI + PostGIS) - 03_Deploy.py
# ==============================================================================

import importlib.util
import shutil
import socket
import subprocess
import sys
from pathlib import Path

import uvicorn

SCRIPT_DIR = Path(__file__).resolve().parent
ROOT_DIR = SCRIPT_DIR.parent
DATA_DIR = ROOT_DIR / "01. DATA"
PROGRAM_PATH = SCRIPT_DIR / "01_Program.py"


def cek_kesiapan() -> None:
    for pkg in ("fastapi", "uvicorn", "jinja2", "reportlab", "PIL"):
        if importlib.util.find_spec(pkg) is None:
            raise SystemExit(f"[ERROR] Paket '{pkg}' belum terinstal. Jalankan: pip install -r requirements.txt")

    for fname in ("wilayah_kecamatan.geojson", "rumah_sakit.geojson", "jaringan_jalan_utama.geojson", "bottleneck_rel_ka.json", "Logo.png"):
        if not (DATA_DIR / fname).exists():
            raise SystemExit(f"[ERROR] File data tidak ditemukan: {DATA_DIR / fname}")


def get_local_ip() -> str:
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("8.8.8.8", 80))
            return s.getsockname()[0]
    except Exception:
        return "127.0.0.1"


def find_free_port(start_port: int = 8000) -> int:
    port = start_port
    while port < start_port + 20:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            if s.connect_ex(("127.0.0.1", port)) != 0:
                return port
        port += 1
    return start_port


def deploy(public_tunnel: bool = False) -> None:
    cek_kesiapan()
    spec = importlib.util.spec_from_file_location("program_geomedis", PROGRAM_PATH)
    assert spec is not None and spec.loader is not None
    prog = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(prog)

    port = find_free_port(8000)
    lan_ip = get_local_ip()
    print("=" * 64)
    print("  GEOMEDIS SURABAYA — DEPLOYMENT SERVER AKTIF")
    print("=" * 64)
    print(f"  Akses Lokal (Laptop) : http://127.0.0.1:{port}")
    print(f"  Akses LAN (HP/Wi-Fi) : http://{lan_ip}:{port}")
    print("=" * 64)

    tunnel_proc = None
    if public_tunnel:
        cf = shutil.which("cloudflared")
        if cf:
            tunnel_proc = subprocess.Popen([cf, "tunnel", "--url", f"http://127.0.0.1:{port}"])
        else:
            print("[INFO] 'cloudflared' tidak ditemukan di PATH; hanya mode Lokal & LAN yang aktif.")

    try:
        uvicorn.run(prog.app, host="0.0.0.0", port=port)
    finally:
        if tunnel_proc is not None:
            tunnel_proc.terminate()


if __name__ == "__main__":
    deploy(public_tunnel=("--public" in sys.argv))
