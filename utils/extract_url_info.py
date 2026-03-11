def extract_url_info(vt_data: dict) -> dict:
    """
    VirusTotal JSON javobidan URL haqidagi asosiy ma'lumotlarni chiqaradi.
    outgoing_links va last_analysis_results ni hisobga olmaydi.
    """
    try:
        attributes = vt_data['data']['attributes']
        url_info = {
            "url": attributes.get("url"),
            "title": attributes.get("title"),
            "last_http_response_code": attributes.get("last_http_response_code"),
            "last_modification_date": attributes.get("last_modification_date"),
            "last_submission_date": attributes.get("last_submission_date"),
            "last_final_url": attributes.get("last_final_url"),
            "categories": attributes.get("categories", {}),
            "threat_names": attributes.get("threat_names", []),
            "last_http_response_content_length": attributes.get("last_http_response_content_length"),
            "times_submitted": attributes.get("times_submitted"),
            "tld": attributes.get("tld"),
            "tags": attributes.get("tags", []),
            "first_submission_date": attributes.get("first_submission_date"),
            "last_analysis_date": attributes.get("last_analysis_date"),
            "reputation": attributes.get("reputation"),
            "last_analysis_stats": attributes.get("last_analysis_stats", {}),
            "html_meta": attributes.get("html_meta", {}),
            "redirection_chain": attributes.get("redirection_chain", []),
            "last_http_response_content_sha256": attributes.get("last_http_response_content_sha256")
        }
        return url_info
    except (KeyError, TypeError) as e:
        raise ValueError(f"Invalid VirusTotal data format: {e}")
