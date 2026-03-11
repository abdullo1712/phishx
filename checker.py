import pprint

import requests

# Bu yerga o'zingizning VirusTotal API kalitingizni yozing
API_KEY = "4fc9deae5f3687ff86b94fa2e99866753a31c70e73ff71fc42c316144bf3bce5"  # ⛔ EHTIYOT BO'LING: API kalitni sir saqlang

# 1-bosqich: URL ni VirusTotal API ga yuborish (submit qilish)
submit_url = "https://www.virustotal.com/api/v3/urls"

# Tekshiriladigan URL
url_to_check = "https://asatullayev.uz"

# VirusTotal URL formatlash (URL ni base64 tarzida kodlaydi, lekin '/' belgisiz)
import base64
url_id = base64.urlsafe_b64encode(url_to_check.encode()).decode().strip("=")

headers = {
    "accept": "application/json",
    "x-apikey": API_KEY,
    "content-type": "application/x-www-form-urlencoded"
}

payload = f"url={url_to_check}"

# URL ni yuborish
response = requests.post(submit_url, data=payload, headers=headers)
if response.status_code == 200:
    print("✅ URL muvaffaqiyatli yuborildi.")
else:
    print(f"❌ Xatolik yuz berdi: {response.status_code}")
    print(response.text)
    exit()

# 2-bosqich: Natijani olish
get_url = f"https://www.virustotal.com/api/v3/urls/{url_id}"

response = requests.get(get_url, headers=headers)
if response.status_code == 200:
    data = response.json()
    print("🔍 Tahlil natijalari:")
    # with open('result.txt', 'w') as f:
      # f.write(str(data))
    pprint.pprint(data)




    # print(f" - Har xil antiviruslar bahosi: {data['data']['attributes']['last_analysis_stats']}")
else:
    print(f"❌ Natijani olishda xatolik: {response.status_code}")
    print(response.text)
