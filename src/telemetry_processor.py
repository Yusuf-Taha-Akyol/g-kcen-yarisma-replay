from datetime import datetime
from typing import Any, Optional


TIME_FORMAT_WITH_MS = "%Y-%m-%d %H:%M:%S.%f"
TIME_FORMAT_NO_MS = "%Y-%m-%d %H:%M:%S"


def parse_time(value: str) -> datetime:
    try:
        return datetime.strptime(value, TIME_FORMAT_WITH_MS)
    except ValueError:
        return datetime.strptime(value, TIME_FORMAT_NO_MS)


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


def filter_points_by_time(
    points: list[dict[str, Any]],
    start_time: Optional[str] = None,
    end_time: Optional[str] = None,
) -> list[dict[str, Any]]:
    start_ms = None
    end_ms = None

    if start_time:
        start_ms = int(parse_time(start_time).timestamp() * 1000)

    if end_time:
        end_ms = int(parse_time(end_time).timestamp() * 1000)

    filtered = []

    for point in points:
        if start_ms is not None and point["timestamp_ms"] < start_ms:
            continue

        if end_ms is not None and point["timestamp_ms"] > end_ms:
            continue

        filtered.append(point)

    return filtered


def build_team_summaries(points: list[dict[str, Any]]) -> list[dict[str, Any]]:
    teams = {}

    for point in points:
        team = point["team"]

        if team not in teams:
            teams[team] = {
                "team": team,
                "point_count": 0,
                "start_time": point["time"],
                "end_time": point["time"],
                "start_time_ms": point["timestamp_ms"],
                "end_time_ms": point["timestamp_ms"],
                "min_alt": point["alt"],
                "max_alt": point["alt"],
                "alt_sum": 0.0,
                "first_lat": point["lat"],
                "first_lon": point["lon"],
                "last_lat": point["lat"],
                "last_lon": point["lon"],
            }

        item = teams[team]

        item["point_count"] += 1
        item["alt_sum"] += point["alt"]

        if point["timestamp_ms"] < item["start_time_ms"]:
            item["start_time_ms"] = point["timestamp_ms"]
            item["start_time"] = point["time"]
            item["first_lat"] = point["lat"]
            item["first_lon"] = point["lon"]

        if point["timestamp_ms"] > item["end_time_ms"]:
            item["end_time_ms"] = point["timestamp_ms"]
            item["end_time"] = point["time"]
            item["last_lat"] = point["lat"]
            item["last_lon"] = point["lon"]

        if point["alt"] < item["min_alt"]:
            item["min_alt"] = point["alt"]

        if point["alt"] > item["max_alt"]:
            item["max_alt"] = point["alt"]

    summaries = []

    for team in sorted(teams.keys()):
        item = teams[team]
        avg_alt = item["alt_sum"] / item["point_count"]

        summaries.append(
            {
                "team": item["team"],
                "point_count": item["point_count"],
                "start_time": item["start_time"],
                "end_time": item["end_time"],
                "start_time_ms": item["start_time_ms"],
                "end_time_ms": item["end_time_ms"],
                "duration_ms": item["end_time_ms"] - item["start_time_ms"],
                "min_alt": round(item["min_alt"], 2),
                "max_alt": round(item["max_alt"], 2),
                "avg_alt": round(avg_alt, 2),
                "first_lat": item["first_lat"],
                "first_lon": item["first_lon"],
                "last_lat": item["last_lat"],
                "last_lon": item["last_lon"],
            }
        )

    return summaries


def build_replay_dataset(points: list[dict[str, Any]]) -> dict[str, Any]:
    if not points:
        return {
            "teams": [],
            "team_summaries": [],
            "start_time_ms": None,
            "end_time_ms": None,
            "duration_ms": 0,
            "center": {
                "lat": 0,
                "lon": 0,
            },
            "points": [],
        }

    teams = sorted({point["team"] for point in points})
    start_time_ms = min(point["timestamp_ms"] for point in points)
    end_time_ms = max(point["timestamp_ms"] for point in points)

    center_lat = sum(point["lat"] for point in points) / len(points)
    center_lon = sum(point["lon"] for point in points) / len(points)

    return {
        "teams": teams,
        "team_summaries": build_team_summaries(points),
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