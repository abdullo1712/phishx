# utils/virustotal_checker.py

import base64
import requests

API_KEY = "4fc9deae5f3687ff86b94fa2e99866753a31c70e73ff71fc42c316144bf3bce5"  # ⛔ API kalitni .env faylga saqlang va o‘qib oling

def check_url_with_virustotal(url):
    """
    Berilgan URL’ni VirusTotal orqali tekshiradi va natijani JSON ko‘rinishda qaytaradi.
    """
    headers = {
        "accept": "application/json",
        "x-apikey": API_KEY,
        "content-type": "application/x-www-form-urlencoded"
    }

    # 1-bosqich: URL ni yuborish
    submit_url = "https://www.virustotal.com/api/v3/urls"
    payload = f"url={url}"
    post_response = requests.post(submit_url, data=payload, headers=headers)

    if post_response.status_code != 200:
        return {
            "success": False,
            "message": f"Yuborishda xatolik: {post_response.status_code}",
            "details": post_response.text
        }

    # 2-bosqich: Tahlil natijasini olish
    url_id = base64.urlsafe_b64encode(url.encode()).decode().strip("=")
    get_url = f"https://www.virustotal.com/api/v3/urls/{url_id}"

    get_response = requests.get(get_url, headers=headers)

    if get_response.status_code != 200:
        return {
            "success": False,
            "message": f"Natijani olishda xatolik: {get_response.status_code}",
            "details": get_response.text,
        }

    data = get_response.json()
    return {
        "success": True,
        "data": data
    }
