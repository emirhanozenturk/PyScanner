import socket
import threading
from datetime import datetime
import sys

GREEN = "\033[1;32m"
RED = "\033[1;31m"
RESET = "\033[0m"

class PortScanner:
    def __init__(self, target, threads=100):
        self.target = target
        self.threads = threads
        self.open_ports = []
        try:
            self.target_ip = socket.gethostbyname(target)
        except socket.gaierror:
            print(f"{RED}[!] Hata: Geçersiz IP veya Hostname.{RESET}")
            sys.exit()

    def get_banner(self, s):
        """Açık porttan servis bilgisini çeker (Banner Grabbing)"""
        try:
            s.send(b'Hello\r\n')
            banner = s.recv(1024).decode('utf-8', errors='ignore').strip()
            banner = banner.split('\n')[0][:80] # Sadece ilk satırı ve maksimum 80 karakteri al
            return banner
        except:
            return "Bilinmeyen Servis"

    def scan_port(self, port):
        """Tek bir portu tarar"""
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(1.5)
            result = s.connect_ex((self.target_ip, port))
            
            if result == 0:
                banner = self.get_banner(s)
                print(f"{GREEN}[+] Port {port} AÇIK! -> {banner}{RESET}")
                self.open_ports.append((port, banner))
            s.close()
        except:
            pass

    def threader(self, port_list):
        threads_list = []
        for port in port_list:
            t = threading.Thread(target=self.scan_port, args=(port,))
            threads_list.append(t)
            t.start()

            # Belirlenen thread sayısına ulaşınca bekle
            if len(threads_list) >= self.threads:
                for t in threads_list:
                    t.join()
                threads_list = []

    def run(self, start_port, end_port):
        print("-" * 50)
        print(f"Hedef: {self.target} ({self.target_ip})")
        print(f"Tarama Başlangıcı: {datetime.now()}")
        print("-" * 50)

        ports = range(start_port, end_port + 1)
        self.threader(ports)

        print("\n" + "-" * 50)
        print(f"Tarama Tamamlandı. Toplam {len(self.open_ports)} açık port bulundu.")

if __name__ == "__main__":
    # Örnek Kullanım: python scanner.py google.com 1 1000
    target = input("Hedef IP veya Domain: ")
    scanner = PortScanner(target, threads=100)
    scanner.run(1, 1000) # 1 ile 1000 arası portları tara