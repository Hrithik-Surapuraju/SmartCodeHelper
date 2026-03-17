from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from statistics import mean
from typing import Iterable


@dataclass
class Event:
    user_id: str
    event_type: str
    timestamp: datetime
    metadata: dict[str, str] = field(default_factory=dict)


class SessionAnalyzer:
    def __init__(self, timeout_minutes: int = 30) -> None:
        self.timeout = timedelta(minutes=timeout_minutes)

    def group_sessions(self, events: Iterable[Event]) -> dict[str, list[list[Event]]]:
        grouped: dict[str, list[Event]] = defaultdict(list)
        for event in sorted(events, key=lambda item: (item.user_id, item.timestamp)):
            grouped[event.user_id].append(event)

        sessions: dict[str, list[list[Event]]] = {}
        for user_id, user_events in grouped.items():
            sessions[user_id] = []
            current_session: list[Event] = []
            previous_timestamp: datetime | None = None

            for event in user_events:
                if previous_timestamp is None:
                    current_session.append(event)
                elif event.timestamp - previous_timestamp > self.timeout:
                    sessions[user_id].append(current_session)
                    current_session = [event]
                else:
                    current_session.append(event)
                previous_timestamp = event.timestamp

            if current_session:
                sessions[user_id].append(current_session)
        return sessions

    def summarize(self, events: Iterable[Event]) -> dict[str, object]:
        sessions = self.group_sessions(events)
        per_user = {}
        all_durations = []
        event_type_counts: dict[str, int] = defaultdict(int)

        for user_id, user_sessions in sessions.items():
            session_lengths = []
            active_days = set()

            for session in user_sessions:
                duration = (session[-1].timestamp - session[0].timestamp).total_seconds()
                session_lengths.append(duration)
                all_durations.append(duration)
                active_days.update(item.timestamp.date() for item in session)

                for item in session:
                    event_type_counts[item.event_type] += 1

            per_user[user_id] = {
                "session_count": len(user_sessions),
                "avg_session_seconds": round(mean(session_lengths), 2) if session_lengths else 0,
                "active_days": len(active_days),
                "last_seen": max(item.timestamp for session in user_sessions for item in session),
            }

        busiest_user = None
        if per_user:
            busiest_user = max(per_user.items(), key=lambda item: item[1]["session_count"])[0]

        return {
            "user_count": len(per_user),
            "total_events": sum(event_type_counts.values()),
            "avg_session_seconds": round(mean(all_durations), 2) if all_durations else 0,
            "most_common_event": max(event_type_counts, key=event_type_counts.get) if event_type_counts else None,
            "busiest_user": busiest_user,
            "per_user": per_user,
        }


def build_sample_events() -> list[Event]:
    base = datetime(2025, 6, 18, 9, 0, 0)
    return [
        Event("alice", "login", base),
        Event("alice", "view_page", base + timedelta(minutes=4), {"page": "dashboard"}),
        Event("alice", "export_report", base + timedelta(minutes=18)),
        Event("alice", "login", base + timedelta(hours=2)),
        Event("bob", "login", base + timedelta(minutes=2)),
        Event("bob", "error", base + timedelta(minutes=3), {"code": "500"}),
        Event("bob", "logout", base + timedelta(minutes=8)),
        Event("bob", "login", base + timedelta(days=1, minutes=1)),
        Event("bob", "purchase", base + timedelta(days=1, minutes=12), {"amount": "49.99"}),
    ]


if __name__ == "__main__":
    analyzer = SessionAnalyzer(timeout_minutes=25)
    summary = analyzer.summarize(build_sample_events())
    for key, value in summary.items():
        print(f"{key}: {value}")
