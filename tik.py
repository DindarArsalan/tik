
import re
import os
import getpass
from urllib.parse import urlparse
from colorama import Fore, Style, init

init(autoreset=True)

R = Fore.RED
G = Fore.GREEN
C = Fore.CYAN
Y = Fore.YELLOW
W = Fore.WHITE
B = Fore.BLUE

def banner():
    os.system("clear")
    print(C + """
╔══════════════════════════════════════╗
║       TIKTOK SECURITY TOOLKIT        ║
║             TERMUX EDITION           ║
║               v1.0                   ║
╚══════════════════════════════════════╝
""")

def check_url():
    url = input(Y + "\n[?] Enter URL: ").strip()

    if not re.match(r"^https?://", url, re.I):
        url = "https://" + url

    try:
        parsed = urlparse(url)
        host = (parsed.hostname or "").lower()

        print(C + "\n[*] Security analysis started")

        if not host:
            print(R + "[!] Invalid URL")
            return

        if parsed.username or parsed.password:
            print(R + "[!] URL contains hidden credentials")

        if host == "tiktok.com" or host.endswith(".tiktok.com"):
            print(G + "[+] Official TikTok domain")
        else:
            print(R + "[-] Domain is NOT an official TikTok domain")

        if host.startswith("xn--") or ".xn--" in host:
            print(R + "[!] Internationalized domain detected")

        if re.fullmatch(r"\d{1,3}(?:\.\d{1,3}){3}", host):
            print(R + "[!] IP address used instead of domain")

        if host in ["bit.ly", "tinyurl.com", "t.co"]:
            print(Y + "[!] URL shortener detected")

        if parsed.scheme != "https":
            print(R + "[!] HTTPS is not enabled")
        else:
            print(G + "[+] HTTPS protocol detected")

        print(C + "\n[*] Analysis completed")

    except Exception as e:
        print(R + f"[!] Error: {e}")

def password_check():
    password = getpass.getpass(
        Y + "\nEnter password locally (input hidden): "
    )

    score = 0

    if len(password) >= 12:
        score += 1
    if re.search(r"[A-Z]", password):
        score += 1
    if re.search(r"[a-z]", password):
        score += 1
    if re.search(r"\d", password):
        score += 1
    if re.search(r"[^a-zA-Z0-9]", password):
        score += 1

    print(C + "\n[*] Password strength:")

    if score <= 2:
        print(R + "WEAK")
    elif score <= 4:
        print(Y + "MEDIUM")
    else:
        print(G + "STRONG")

    del password

def profile_link():
    username = input(Y + "\nTikTok username: ").strip()
    username = username.lstrip("@")

    if not re.fullmatch(r"[A-Za-z0-9._]{1,24}", username):
        print(R + "[!] Invalid username format")
        return

    print(G + "\n[+] Profile URL:")
    print(W + f"https://www.tiktok.com/@{username}")

def security_tips():
    tips = [
        "Enable two-step verification.",
        "Use a unique password.",
        "Never share login verification codes.",
        "Review logged-in devices.",
        "Avoid suspicious login links.",
        "Use official TikTok applications.",
        "Review connected third-party apps."
    ]

    print(C + "\nSECURITY CHECKLIST\n")

    for i, tip in enumerate(tips, 1):
        print(G + f"[{i}] {tip}")

def main():
    while True:
        banner()

        print(W + """
[1] URL Security Scanner
[2] Password Strength Checker
[3] TikTok Profile Link Generator
[4] Account Security Checklist
[0] Exit
""")

        choice = input(C + "\nSelect option: ")

        if choice == "1":
            check_url()
        elif choice == "2":
            password_check()
        elif choice == "3":
            profile_link()
        elif choice == "4":
            security_tips()
        elif choice == "0":
            print(G + "Exiting...")
            break
        else:
            print(R + "Invalid option")

        input(Y + "\nPress ENTER to continue...")

if __name__ == "__main__":
    main()
