UEST_ROLE_NAME = "Gamma" 
GUEST_TOKEN_JWT_SECRET = "jwt-token-secret-embed"
GUEST_TOKEN_JWT_ALGO = "HS256"
GUEST_TOKEN_HEADER_NAME = "X-GuestToken"
GUEST_TOKEN_JWT_EXP_SECONDS = 3600  # 1 Hour
ENABLE_CORS = True
ALLOWED_EMBEDDED_DOMAINS = ["http://localhost:5500"]
HTTP_HEADERS = {"X-Frame-Options": "ALLOWALL"}  # SAMEORIGIN
CORS_OPTIONS = {
    "supports_credentials": True,
    "allow_headers": ["*"],
    "resources": ["*"],
    "origins": ["http://localhost:8088"],
}