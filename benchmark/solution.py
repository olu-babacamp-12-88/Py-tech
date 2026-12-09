def merge_intervals(intervals):
    """Merge overlapping or touching closed integer intervals without mutating input."""
    ordered = sorted(intervals)
    result = []
    for start, end in ordered:
        if start > end:
            raise ValueError('reversed interval')
        if result and start <= result[-1][1]:
            result[-1] = (result[-1][0], max(end, result[-1][1]))
        else:
            result.append((start, end))
    return result


def deduplicate_events(events):
    """Keep the latest event per ID; ties favor first occurrence; sort by ID."""
    latest = {}
    for event_id, timestamp, payload in events:
        if event_id not in latest or timestamp > latest[event_id][1]:
            latest[event_id] = (event_id, timestamp, payload)
    return [latest[k] for k in sorted(latest)]
