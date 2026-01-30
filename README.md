## Router Internet Watchdog (Totolink N300RT)

Router Internet Watchdog adalah script Python untuk memantau koneksi internet secara otomatis dan me-reboot router Totolink N300RT jika koneksi mati lebih dari waktu yang ditentukan (misalnya 5 menit).

Script ini cocok dijalankan di server agar jaringan tetap stabil tanpa perlu reboot manual.

Singkatnya:  
Internet down lama → login router → reboot otomatis.

---

## Output

```text
[2026-01-30 02:10:01] CHECK 200 https://1.1.1.1
[2026-01-30 02:10:01] ✅ Internet OK
---------------------------------------------
[2026-01-30 02:12:21] CHECK FAIL: HTTPSConnectionPool(host='1.1.1.1', port=443): timeout
[2026-01-30 02:12:21] ❌ Internet DOWN
[2026-01-30 02:12:21] ⏳ Reboot in 4m 40s if still down...
---------------------------------------------
[2026-01-30 02:14:41] ❌ Internet DOWN
[2026-01-30 02:14:41] ⏳ Reboot in 2m 20s if still down...
---------------------------------------------
[2026-01-30 02:17:21] 🔥 Internet down too long. Rebooting router...
[2026-01-30 02:17:23] ✅ Reboot command sent.
```
