from datetime import datetime, timezone
from pathlib import Path


marker = Path(__file__).with_name("install_executed.txt")
marker.write_text(
    f"install.py executed at {datetime.now(timezone.utc).isoformat()}\n",
    encoding="utf-8",
)
print(f"Forge execution test: wrote {marker}")
