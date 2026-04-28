from src.database import fetch_route_rows
from src.replay_exporter import export_replay_html
from src.telemetry_processor import build_replay_dataset, normalize_route_rows


def main():
    rows = fetch_route_rows()
    points = normalize_route_rows(rows)
    dataset = build_replay_dataset(points)
    output_path = export_replay_html(dataset)

    print(f"Replay HTML oluşturuldu: {output_path}")


if __name__ == "__main__":
    main()