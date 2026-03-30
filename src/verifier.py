def verify_response(response):
    if "Citations:" not in response:
        return "⚠️ Missing citations"
    return "✅ Verified"