import urllib.parse
from config.config import settings

def generate_oauth_google_url():
    
    base_url = "https://accounts.google.com/o/oauth2/v2/auth"
    query_params = {
        "client_id": settings.OAUTH_GOOGLE_CLIENT_ID,
            "redirect_uri": "http://localhost:3000/auth/google",
            "response_type": "code",
            "scope": " ".join([
                "https://www.googleapis.com/auth/drive",
                "https://www.googleapis.com/auth/calendar",
                "openid",
                "email",
                "profile"
            ]),
            "access_type": "offline",
        }
    
    query_string = urllib.parse.urlencode(query_params, quote_via=urllib.parse.quote)

    return f"{base_url}?{query_string}"