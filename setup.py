#!/usr/bin/env python3
import os
import platform

def banner():
    print("""====================================\n🪄 Sniith Auto Setup Utility\n by t.me/Sniith | Environment\n====================================""")

def run(cmd):
    print(f"\n>>> Menjalankan: {cmd}")
    os.system(cmd)

def install_node():
    print("\n=== Instalasi Node.js ===")
    ver = input("Masukkan versi Node.js (misal 18, 20, 24): ").strip()
    if not ver.isdigit():
        print("❌ Versi tidak valid.")
        return
    if "termux" in platform.system().lower():
        run("pkg update -y && pkg upgrade -y")
        run("pkg install nodejs -y")
    else:
        run("sudo apt update -y")
        run("sudo apt install -y curl wget gnupg")
        run(f"curl -fsSL https://deb.nodesource.com/setup_{ver}.x | sudo -E bash -")
        run("sudo apt install -y nodejs")
    run("node -v && npm -v")

def install_python():
    print("\n=== Instalasi Python ===")
    if "termux" in platform.system().lower():
        run("pkg install python -y")
    else:
        run("sudo apt update -y && sudo apt install -y python3 python3-pip")
    run("python3 --version && pip3 --version")

def install_pm2():
    print("\n=== Instalasi PM2 ===")
    run("sudo npm install -g pm2 --unsafe-perm")
    run("pm2 -v")
    run("pm2 startup || true")
    run("pm2 save || true")

def install_certbot():
    print("\n=== Instalasi Certbot (SSL) ===")
    if "termux" in platform.system().lower():
        print("⚠️ Certbot tidak bisa diinstall di Termux. Lewati.")
        return
    run("sudo apt update -y && sudo apt install -y certbot python3-certbot-nginx")
    run("certbot --version")

def install_all():
    install_node()
    install_python()
    install_pm2()
    install_certbot()

def main():
    banner()
    print("1. Install Node.js")
    print("2. Install Python")
    print("3. Install PM2")
    print("4. Install Certbot")
    print("5. Install Semua Sekaligus")
    print("0. Keluar")

    pilihan = input("\nPilih menu: ").strip()

    if pilihan == "1": install_node()
    elif pilihan == "2": install_python()
    elif pilihan == "3": install_pm2()
    elif pilihan == "4": install_certbot()
    elif pilihan == "5": install_all()
    else:
        print("Keluar...")

if __name__ == "__main__":
    main()
