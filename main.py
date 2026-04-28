from src.database import fetch_route_rows
from src.telemetry_processor import (
    build_replay_dataset,
    normalize_route_rows,
    summarize_dataset,
)


def main():
    print("=== UAV Replay Analyzer - Telemetry Processing Test ===")

    rows = fetch_route_rows()
    points = normalize_route_rows(rows)
    dataset = build_replay_dataset(points)
    summary = summarize_dataset(dataset)

    print(f"\nTeam count: {summary['team_count']}")
    print(f"Point count: {summary['point_count']}")
    print(f"Start time ms: {summary['start_time_ms']}")
    print(f"End time ms: {summary['end_time_ms']}")
    print(f"Duration ms: {summary['duration_ms']}")
    print(f"Center: {summary['center']}")
    print(f"Teams: {summary['teams']}")

    print("\nFirst 5 normalized points:")
    for point in points[:5]:
        print(point)


if __name__ == "__main__":
    main()
