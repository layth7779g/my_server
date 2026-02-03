import requests

# هذه قائمة بملفات غالباً ما ينساها المبرمجون وتسبب كوارث
paths = [
    '.env', 
    'config.php', 
    'admin/', 
    'backup.sql', 
    '.git/config',
    'setup.php'
]

def scan_website(url):
    print(f"\n[*] Starting security scan for: {url}")
    print("-" * 40)
    
    for path in paths:
        full_url = f"{url.strip('/')}/{path}"
        try:
            # نرسل طلب للموقع لنرى هل الملف موجود (Status Code 200)
            response = requests.get(full_url, timeout=5)
            
            if response.status_code == 200:
                print(f"[!] DANGER: Found sensitive file: {full_url} ✅")
            elif response.status_code == 403:
                print(f"[?] PROTECTED: Access Forbidden: {full_url} 🔐")
            else:
                print(f"[-] Not Found: {path}")
                
        except requests.exceptions.RequestException:
            print(f"[X] Error connecting to: {full_url}")
            break

if __name__ == "__main__":
    target = input("Enter website URL (e.g., https://example.com): ")
    scan_website(target)

