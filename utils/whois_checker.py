import pprint

import whois
import re

def is_valid_domain(domain):
    """ Domen nomi formatini tekshiradi """
    pattern = r'^([a-z0-9-]+\.)+[a-z]{2,}$'
    return re.match(pattern, domain, re.IGNORECASE)


def extract_date(value):
    """ Sana qiymati ro‘yxat bo‘lsa — birinchi elementni qaytaradi, bo‘lmasa o‘zi """
    if isinstance(value, list):
        return value[0]
    return value

def extract_status(value):
    """ Status qiymati ro‘yxat bo‘lsa — birinchi elementni qaytaradi, bo‘lmasa o‘zi """
    if isinstance(value, list):
        if len(value[0]) > 15:
            return "unknown"
        return value[0]
    return value



def get_whois_data(domain):
    """
    Domen nomi uchun WHOIS ma'lumotlarini oladi.
    Format noto‘g‘ri bo‘lsa yoki so‘rovda xatolik bo‘lsa, xabar bilan qaytaradi.
    """
    if not is_valid_domain(domain):
        return {
            'success': False,
            'message': "❌ Noto‘g‘ri domen formati. Masalan: example.com"
        }

    try:
        data = whois.whois(domain)
        if not data.domain_name:
            return {
                'success': False,
                'message': "❌ WHOIS ma’lumotlari topilmadi yoki domen mavjud emas."
            }

        pprint.pprint(data)

        result = {
            'success': True,
            'data': data,
            'creation_date': extract_date(data.creation_date),
            'expiration_date': extract_date(data.expiration_date),
            'updated_date': extract_date(data.updated_date),
            'status': extract_status(data.status),
        }
        return result

    except Exception as e:
        return {
            'success': False,
            'message': f"❌ So‘rovda xatolik: {str(e)}"
        }
