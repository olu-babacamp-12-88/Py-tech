def merge_intervals(intervals):
    result = []
    for start, end in sorted(intervals):
        if result and start < result[-1][1]:
            result[-1] = (result[-1][0], end)
        else:
            result.append((start, end))
    return result


def deduplicate_events(events):
    latest = {}
    for event_id, timestamp, payload in events:
        latest[event_id] = (event_id, timestamp, payload)
    return list(latest.values())
