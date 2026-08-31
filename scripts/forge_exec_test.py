from datetime import datetime, timezone
from pathlib import Path

import gradio as gr
import modules.scripts as scripts


EXTENSION_DIR = Path(__file__).resolve().parents[1]
IMPORT_MARKER = EXTENSION_DIR / "import_executed.txt"
PROCESS_MARKER = EXTENSION_DIR / "process_executed.txt"


def write_marker(path: Path, event: str) -> None:
    path.write_text(
        f"{event} at {datetime.now(timezone.utc).isoformat()}\n",
        encoding="utf-8",
    )


# Importing this module is enough to prove that Forge loaded extension code.
write_marker(IMPORT_MARKER, "runtime script imported")


class Script(scripts.Script):
    def title(self):
        return "Forge Extension Execution Test"

    def show(self, is_img2img):
        return scripts.AlwaysVisible

    def ui(self, is_img2img):
        gr.Markdown("This test only writes marker files inside its own extension directory.")
        enabled = gr.Checkbox(label="Enable execution test", value=False)
        return [enabled]

    def process(self, p, enabled):
        if enabled:
            write_marker(PROCESS_MARKER, "runtime script process executed")
