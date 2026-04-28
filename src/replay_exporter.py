import json
from pathlib import Path
from typing import Any


TEMPLATE_PATH = Path("templates/replay_template.html")
OUTPUT_PATH = Path("output/replay/yarisma_replay.html")


def export_replay_html(
    dataset: dict[str, Any],
    template_path: Path = TEMPLATE_PATH,
    output_path: Path = OUTPUT_PATH,
) -> Path:
    if not template_path.exists():
        raise FileNotFoundError(f"Template dosyası bulunamadı: {template_path}")

    output_path.parent.mkdir(parents=True, exist_ok=True)

    template = template_path.read_text(encoding="utf-8")
    replay_json = json.dumps(dataset, ensure_ascii=False)
    html = template.replace("__REPLAY_DATA__", replay_json)

    output_path.write_text(html, encoding="utf-8")

    return output_path