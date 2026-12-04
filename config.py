import os

BASE_URL = os.getenv("BASE_URL", "https://practicesoftwaretesting.com")
API_URL = os.getenv("API_URL", "https://api.practicesoftwaretesting.com")

# Public demo account published on the Toolshop home page for practice.
CUSTOMER_EMAIL = os.getenv("CUSTOMER_EMAIL", "customer@practicesoftwaretesting.com")
CUSTOMER_PASSWORD = os.getenv("CUSTOMER_PASSWORD", "welcome01")
CUSTOMER_NAME = "Jane Doe"

TIMEOUT_MS = 15_000
