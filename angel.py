import requests
import json
import time

def is_complex(sub):
    sub = sub.lower()
    parts = sub.split(".")

    return (
        len(parts) >= 4 or
        any(k in sub for k in ["dev", "api", "admin", "internal", "secure"]) or
        len(sub) > 30
    )


def get_crt_data(domain):
    url = f"https://crt.sh/?q=%25.{domain}&output=json"
    headers = {"User-Agent": "Mozilla/5.0"}

    try:
        r = requests.get(url, headers=headers, timeout=15)

        if not r.text.strip():
            return []

        try:
            return r.json()
        except:
            return json.loads(r.text)

    except:
        return []


def is_alive(sub):
    headers = {"User-Agent": "Mozilla/5.0"}

    urls = [f"https://{sub}", f"http://{sub}"]

    for url in urls:
        try:
            r = requests.get(url, headers=headers, timeout=5, allow_redirects=True)
            return True
        except:
            continue

    return False


def main():
    domain = input("Домен: ").replace("https://", "").replace("http://", "").strip()

    print("\nПоиск...\n")

    data = get_crt_data(domain)

    subdomains = set()

    for entry in data:
        names = entry.get("name_value", "")
        for sub in names.split("\n"):
            sub = sub.strip()
            if domain in sub:
                subdomains.add(sub)

    print("\nСЛОЖНЫЕ И ДОСТУПНЫЕ:\n")

    found = False

    for sub in sorted(subdomains):
        if is_complex(sub) and is_alive(sub):
            found = True
            print(f"[СЛОЖНЫЙ] {sub} -> доступен")

    if not found:
        print("Ничего не найдено")


if __name__ == "__main__":
    main()
