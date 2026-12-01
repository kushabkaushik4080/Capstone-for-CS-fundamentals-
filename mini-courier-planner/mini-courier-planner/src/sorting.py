def merge_sort_parcels(parcels):
    """Stable merge sort by priority, deadline, then higher value."""
    if len(parcels) <= 1:
        return parcels[:]

    middle = len(parcels) // 2
    left = merge_sort_parcels(parcels[:middle])
    right = merge_sort_parcels(parcels[middle:])
    return _merge(left, right)


def _key(parcel):
    return (parcel.priority_tier, parcel.deadline_hours, -parcel.value)


def _merge(left, right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if _key(left[i]) <= _key(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result
