"""Point the test run at a throwaway SQLite database and remove it afterwards.

Set before any `app` import so the engine in app.database binds to the temp
file, which keeps repeated runs independent of each other and of the dev DB.
"""

import os
import shutil
import tempfile

_TEST_DB_DIR = tempfile.mkdtemp(prefix="omni_rag_test_")
_TEST_DB_PATH = os.path.join(_TEST_DB_DIR, "test.db").replace("\\", "/")
os.environ["DATABASE_URL"] = f"sqlite+aiosqlite:///{_TEST_DB_PATH}"


def pytest_sessionfinish(session, exitstatus):
    try:
        from app.database import engine

        engine.sync_engine.dispose()
    except Exception:
        pass
    shutil.rmtree(_TEST_DB_DIR, ignore_errors=True)
