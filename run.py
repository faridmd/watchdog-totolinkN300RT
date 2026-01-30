import time
import requests
import json

# ================= CONFIG =================

ROUTER_IP = "http://192.168.5.1"
USERNAME = "admin"
PASSWORD = "admin"

CHECK_URL = "https://1.1.1.1"
CHECK_INTERVAL = 20        # detik
TIMEOUT_LIMIT = 300        # 5 menit

LOGIN_PAGE = f"{ROUTER_IP}/mobile/login.asp"
LOGIN_URL  = f"{ROUTER_IP}/boafrm/formLogin"
MOBILE_HOME_URL = f"{ROUTER_IP}/mobile/home.asp"
STATUS_URL = f"{ROUTER_IP}/status.htm"
REBOOT_URL = f"{ROUTER_IP}/boafrm/formSaveConfig"

HEADERS = {
    "Accept": "*/*",
    "Origin": ROUTER_IP,
    "User-Agent": (
        "Mozilla/5.0 (Linux; Android 10) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Mobile Safari/537.36"
    )
}

# ========================================


def log(msg):
    ts = time.strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{ts}] {msg}")


def internet_ok():
    try:
        r = requests.get(CHECK_URL, timeout=5)

        log(f"CHECK {r.status_code} {r.url}")
        return r.status_code == 200
    except Exception as e:
        log(f"CHECK FAIL: {e}")
        return False


def reboot_router():
    log("🔥 Internet down too long. Rebooting router...")

    with requests.Session() as s:
        s.get(LOGIN_PAGE, headers=HEADERS, timeout=5)

        login_payload = {
            "topicurl": "setting/setUserLogin",
            "username": USERNAME,
            "userpass": PASSWORD
        }

        s.post(LOGIN_URL, headers=HEADERS, data=json.dumps(login_payload), timeout=5)

        s.get(MOBILE_HOME_URL, headers=HEADERS, timeout=5)
        s.get(STATUS_URL, headers=HEADERS, timeout=5)

        reboot_headers = HEADERS.copy()
        reboot_headers["Content-Type"] = "application/x-www-form-urlencoded"
        reboot_headers["Referer"] = f"{ROUTER_IP}/reboot.htm?reboot_check=1"

        reboot_data = {
            "submit-url": "/status.htm",
            "reboot": "Reboot"
        }

        s.post(REBOOT_URL, headers=reboot_headers, data=reboot_data, timeout=5)

    log("✅ Reboot command sent.")


def main():
    fail_since = None

    while True:
        if internet_ok():
            log("✅ Internet OK")
            fail_since = None

        else:
            log("❌ Internet DOWN")

            now = time.time()

            if fail_since is None:
                fail_since = now

            elapsed = now - fail_since
            remaining = max(0, TIMEOUT_LIMIT - elapsed)

            mins = int(remaining // 60)
            secs = int(remaining % 60)

            log(f"⏳ Reboot in {mins}m {secs}s if still down...")

            if elapsed >= TIMEOUT_LIMIT:
                reboot_router()
                fail_since = None
                time.sleep(120)

        log("-" * 45)
        time.sleep(CHECK_INTERVAL)


if __name__ == "__main__":
    main()
