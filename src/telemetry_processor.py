from datetime import datetime
from typing import Any


TIME_FORMAT = "%Y-%m-%d %H:%M:%S.%f"


def parse_time(value: str) -> datetime:
    return datetime.strptime(value, TIME_FORMAT)


def normalize_route_rows(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    points = []

    for row in rows:
        timestamp = parse_time(str(row["Zaman"]))

        points.append(
            {
                "id": int(row["Id"]),
                "team": int(row["TakimNo"]),
                "lat": float(row["Enlem"]),
                "lon": float(row["Boylam"]),
                "alt": float(row["Irtifa"]),
                "time": row["Zaman"],
                "timestamp_ms": int(timestamp.timestamp() * 1000),
            }
        )

    points.sort(key=lambda item: (item["timestamp_ms"], item["id"]))

    return points


def build_replay_dataset(points: list[dict[str, Any]]) -> dict[str, Any]:
    if not points:
        return {
            "teams": [],
            "start_time_ms": None,
            "end_time_ms": None,
            "duration_ms": 0,
            "center": None,
            "points": [],
        }

    teams = sorted({point["team"] for point in points})
    start_time_ms = min(point["timestamp_ms"] for point in points)
    end_time_ms = max(point["timestamp_ms"] for point in points)

    center_lat = sum(point["lat"] for point in points) / len(points)
    center_lon = sum(point["lon"] for point in points) / len(points)

    return {
        "teams": teams,
        "start_time_ms": start_time_ms,
        "end_time_ms": end_time_ms,
        "duration_ms": end_time_ms - start_time_ms,
        "center": {
            "lat": center_lat,
            "lon": center_lon,
        },
        "points": points,
    }


def summarize_dataset(dataset: dict[str, Any]) -> dict[str, Any]:
    points = dataset["points"]

    return {
        "team_count": len(dataset["teams"]),
        "point_count": len(points),
        "start_time_ms": dataset["start_time_ms"],
        "end_time_ms": dataset["end_time_ms"],
        "duration_ms": dataset["duration_ms"],
        "center": dataset["center"],
        "teams": dataset["teams"],
    }
