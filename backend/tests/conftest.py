"""Test-only settings, so the suite runs without a .env file (for example in CI).

The tests never call Wialon or the database: they use the fakes in tests/fakes.py. These values
only satisfy the required settings. setdefault keeps any variable already set in the shell.
"""

import os

TEST_ENV = {
    "ENVIRONMENT": "development",
    "WIALON_BASE_URL": "https://hst-api.wialon.com/wialon/ajax.html",
    "WIALON_TOKEN": "test-token",
    "DATABASE_URL": "postgresql+asyncpg://user:password@localhost/navexa_test",
    "JWT_SECRET": "test-secret-not-for-production-0123456789abcdef0123456789abcdef",
}

for name, value in TEST_ENV.items():
    os.environ.setdefault(name, value)
