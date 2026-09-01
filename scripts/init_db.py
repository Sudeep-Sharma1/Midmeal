"""
Database Initialization Script
Creates all tables and verifies connectivity.
"""

import sys
import os

# Set UTF-8 encoding for standard output on Windows
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass

# Add root directory to python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from backend.app.core.database import engine, Base
import backend.app.models  # Registers all models


def init_database():
    print("[*] Initializing ArogyaGraph AI Database Schema...")
    Base.metadata.create_all(bind=engine)
    print("[+] All 20 Database Tables successfully created / verified:")
    for table_name in sorted(Base.metadata.tables.keys()):
        print(f"   • {table_name}")
    print("[+] Database initialization completed successfully.")


if __name__ == "__main__":
    init_database()
