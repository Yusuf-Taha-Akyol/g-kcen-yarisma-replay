import argparse
import webbrowser
from pathlib import Path

from src.database import fetch_route_rows
from src.replay_exporter import export_replay_html
from src.telemetry_processor import (
    build_replay_dataset,
    filter_points_by_time,
    normalize_route_rows,
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--db",
        default="data/yarismalar.db",
    )

    parser.add_argument(
        "--table",
        default="Rotalar",
    )

    parser.add_argument(
        "--output",
        default="output/replay/yarisma_replay.html",
    )

    parser.add_argument(
        "--start",
        default=None,
    )

    parser.add_argument(
        "--end",
        default=None,
    )

    parser.add_argument(
        "--open",
        action="store_true",
    )

    return parser.parse_args()


def main():
    args = parse_args()

    rows = fetch_route_rows(
        table_name=args.table,
        db_path=Path(args.db),
    )

    points = normalize_route_rows(rows)
    points = filter_points_by_time(
        points,
        start_time=args.start,
        end_time=args.end,
    )

    dataset = build_replay_dataset(points)

    output_path = export_replay_html(
        dataset,
        output_path=Path(args.output),
    )

    print(f"Replay HTML oluşturuldu: {output_path}")
    print(f"Takım sayısı: {len(dataset['teams'])}")
    print(f"Kayıt sayısı: {len(dataset['points'])}")
    print(f"Süre ms: {dataset['duration_ms']}")

    if args.open:
        webbrowser.open(output_path.resolve().as_uri())


if __name__ == "__main__":
    main()