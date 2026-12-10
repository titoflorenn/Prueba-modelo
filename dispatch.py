from loading import fits


def plan_route(packages, capacity):
    loaded = []
    pending = []
    remaining = capacity
    waiting = iter(packages)
    for identifier, weight in waiting:
        if not fits(weight, remaining):
            pending.append(identifier)
            pending.extend(identifier for identifier, _ in waiting)
            break
        loaded.append(identifier)
        remaining -= weight
    return loaded, pending
