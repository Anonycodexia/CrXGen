#!/usr/bin/env python3
import os, sys, time, shutil, subprocess, random

GREEN="\033[1;32m"
RED="\033[1;31m"
CYAN="\033[1;36m"
DIM="\033[2m"
RESET="\033[0m"

def clear():
    os.system("clear")

def term_width():
    try:
        return shutil.get_terminal_size().columns
    except:
        return 80

def center(text):
    w=term_width()
    for line in text.splitlines():
        pad=max((w-len(line))//2,0)
        print(" "*pad+line)

def matrix():
    w=term_width()
    for _ in range(120):
        x=random.randint(0,w-1)
        ch=chr(random.randint(33,126))
        sys.stdout.write(f"\033[{random.randint(1,30)};{x}H{DIM}{GREEN}{ch}{RESET}")
        sys.stdout.flush()
        time.sleep(0.002)

def banner():
    clear()
    for _ in range(3):
        matrix()
    clear()
    print(GREEN)
    center("""
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣠⡤⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⢀⣤⡶⠁⣠⣴⣾⠟⠋⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⢀⣴⣿⣿⣴⣿⠿⠋⣁⣀⣀⣀⣀⣀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⣰⣿⣿⣿⣿⣿⣷⣾⣿⣿⣿⣿⣿⣿⣿⣿⣷⣶⣄⡀⠀⠀⠀⠀⠀⠀⠀
⠀⣠⣾⣿⡿⠟⠋⠉⠀⣀⣀⣀⣨⣭⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣤⣤⣤⣤⣴⠂
⠈⠉⠁⠀⠀⣀⣴⣾⣿⣿⡿⠟⠛⠉⠉⠉⠉⠉⠛⠻⠿⠿⠿⠿⠿⠿⠟⠋⠁⠀
⠀⠀⠀⢀⣴⣿⣿⣿⡿⠁⠀⢀⣀⣤⣤⣤⣤⣀⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⣾⣿⣿⣿⡿⠁⢀⣴⣿⠋⠉⠉⠉⠉⠛⣿⣿⣶⣤⣤⣤⣤⣶⠖⠀⠀⠀
⠀⠀⢸⣿⣿⣿⣿⡇⢀⣿⣿⣇⠀⠀⠀⠀⠀⠀⠘⣿⣿⣿⣿⣿⡿⠃⠀⠀⠀⠀
⠀⠀⠸⣿⣿⣿⣿⡇⠈⢿⣿⣿⠇⠀⠀⠀⠀⠀⢠⣿⣿⣿⠟⠋⠀⠀⠀⠀⠀⠀
⠀⠀⠀⢿⣿⣿⣿⣷⡀⠀⠉⠉⠀⠀⠀⠀⠀⢀⣾⣿⣿⡏⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠙⢿⣿⣿⣷⣄⡀⠀⠀⠀⠀⣀⣴⣿⣿⣿⣋⣠⡤⠄⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠈⠙⠛⠛⠿⠿⠿⠿⠿⠿⠟⠛⠛⠛⠉⠁⠀⠀⠀⠀⠀⠀⠀⠀
""")
    print(RESET)
    print(CYAN)
    center("CrXGen Coded by Anonycodexia")
    print(RESET+"\n")

def scan_line(text):
    frames="|/-\\"
    for i in range(16):
        sys.stdout.write(f"\r{CYAN}{text} {frames[i%4]}{RESET}")
        sys.stdout.flush()
        time.sleep(0.07)
    print()

def is_termux():
    return os.path.exists("/data/data/com.termux")

def found(cmd):
    return shutil.which(cmd) is not None

def install(pkg_termux, pkg_linux):
    if is_termux():
        subprocess.call(f"pkg install -y {pkg_termux}", shell=True)
    else:
        subprocess.call(f"sudo apt install -y {pkg_linux}", shell=True)

def ensure(cmd, pkg_termux, pkg_linux):
    scan_line(f"checking {cmd}")
    if found(cmd):
        print(f"{GREEN}[✓] {cmd} found{RESET}")
        return
    print(f"{RED}[!] {cmd} missing{RESET}")
    install(pkg_termux, pkg_linux)
    if not found(cmd):
        print(f"{RED}[x] failed to install {cmd}{RESET}")
        sys.exit(1)
    print(f"{GREEN}[✓] {cmd} installed{RESET}")

banner()

ensure("node","nodejs","nodejs npm")
ensure("npm","nodejs","npm")
ensure("crx3","nodejs","nodejs")

if not found("crx3"):
    scan_line("installing crx3")
    subprocess.call("npm install -g crx3", shell=True)

print(f"{GREEN}[✓] all requirements satisfied{RESET}")
time.sleep(1)

banner()
print(f"{CYAN}[?] enter extension folders (space separated){RESET}")
dirs=input(" > ").split()

print(f"{CYAN}[?] output name prefix (enter = extension){RESET}")
prefix=input(" > ").strip() or "extension"

count=1
for ext in dirs:
    if not os.path.isfile(os.path.join(ext,"manifest.json")):
        print(f"{RED}[x] skipped {ext}{RESET}")
        continue
    name=f"{prefix}_{count}"
    crx=os.path.join(ext,f"{name}.crx")
    key=os.path.join(ext,f"{name}.pem")
    scan_line(f"building {ext}")
    subprocess.call(["crx3","pack",ext,"--keyPath",key,"-o",crx])
    print(f"{GREEN}[✓] {crx} created{RESET}")
    count+=1

banner()
print(f"{GREEN}STATUS : ALL OPERATIONS COMPLETED SUCCESSFULLY{RESET}\n")
