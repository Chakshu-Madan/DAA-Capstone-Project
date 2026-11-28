from config import PRIORITY_RANK


def parcel_sort_key(parcel):
    """High priority first, then earliest deadline, then parcel ID."""
    return (
        PRIORITY_RANK.get(parcel["priority"], 99),
        parcel["deadline_hours"],
        parcel["id"]
    )


def merge_sort_parcels(parcels):
    """Return a new list sorted using Merge Sort (O(n log n))."""
    if len(parcels) <= 1:
        return parcels[:]

    middle = len(parcels) // 2
    left = merge_sort_parcels(parcels[:middle])
    right = merge_sort_parcels(parcels[middle:])

    return _merge(left, right)


def _merge(left, right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if parcel_sort_key(left[i]) <= parcel_sort_key(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result
