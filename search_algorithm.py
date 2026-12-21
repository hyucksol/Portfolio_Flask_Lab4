import math
from sorting import parse_numbers

ALGORITHMS = {
    'linear':        ("Linear Search",        "O(n)",           False),
    'binary':        ("Binary Search",        "O(log₂ n)",      True),
    'ternary':       ("Ternary Search",       "O(log₃ n)",      True),
    'exponential':   ("Exponential Search",   "O(log₂ n)",      True),
    'interpolation': ("Interpolation Search", "O(log₂ log₂ n)", True),
    'jump':          ("Jump Search",          "O(√n)",          True),
}


def _parse_target(raw):
    try:
        val = float(str(raw).strip())
    except (TypeError, ValueError):
        raise ValueError("Type a valid target number.")
    if not math.isfinite(val):
        raise ValueError("Type a valid target number.")
    return int(val) if val.is_integer() else val


def linear_search(arr, target):
    steps = []
    for i, val in enumerate(arr):
        steps.append(f"Step {len(steps) + 1}: Check index {i} ({val}) vs {target}.")
        if val == target:
            return i, steps
    return -1, steps


def binary_search(arr, target):
    steps = []
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        steps.append(f"Step {len(steps) + 1}: low={low}, high={high}, mid={mid} ({arr[mid]}).")
        if arr[mid] == target:
            return mid, steps
        if arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1, steps


def ternary_search(arr, target):
    steps = []
    left, right = 0, len(arr) - 1
    while left <= right:
        mid1 = left + (right - left) // 3
        mid2 = right - (right - left) // 3
        steps.append(f"Step {len(steps) + 1}: mid1={mid1} ({arr[mid1]}), mid2={mid2} ({arr[mid2]}).")
        if arr[mid1] == target:
            return mid1, steps
        if arr[mid2] == target:
            return mid2, steps
        if target < arr[mid1]:
            right = mid1 - 1
        elif target > arr[mid2]:
            left = mid2 + 1
        else:
            left = mid1 + 1
            right = mid2 - 1
    return -1, steps


def exponential_search(arr, target):
    steps = []
    n = len(arr)
    if arr[0] == target:
        steps.append("Step 1: Match at index 0.")
        return 0, steps
    i = 1
    while i < n and arr[i] <= target:
        steps.append(f"Step {len(steps) + 1}: Bound check at index {i} ({arr[i]}).")
        i *= 2
    low, high = i // 2, min(i, n) - 1
    while low <= high:
        mid = (low + high) // 2
        steps.append(f"Step {len(steps) + 1}: Binary range [{low}..{high}], mid={mid} ({arr[mid]}).")
        if arr[mid] == target:
            return mid, steps
        if arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1, steps


def interpolation_search(arr, target):
    steps = []
    low, high = 0, len(arr) - 1
    while low <= high and arr[low] <= target <= arr[high]:
        if low == high:
            steps.append(f"Step {len(steps) + 1}: Narrowed to index {low} ({arr[low]}).")
            return (low if arr[low] == target else -1), steps
        denom = arr[high] - arr[low]
        if denom == 0:
            break
        pos = low + int(((target - arr[low]) * (high - low)) / denom)
        pos = max(low, min(high, pos))
        steps.append(f"Step {len(steps) + 1}: Estimated pos={pos} ({arr[pos]}).")
        if arr[pos] == target:
            return pos, steps
        if arr[pos] < target:
            low = pos + 1
        else:
            high = pos - 1
    return -1, steps


def jump_search(arr, target):
    steps = []
    n = len(arr)
    jump = max(1, int(math.sqrt(n)))
    prev = 0
    while prev < n and arr[min(jump, n) - 1] < target:
        steps.append(f"Step {len(steps) + 1}: Jump block [{prev}..{min(jump, n) - 1}].")
        prev = jump
        jump += max(1, int(math.sqrt(n)))
        if prev >= n:
            return -1, steps
    for i in range(prev, min(jump, n)):
        steps.append(f"Step {len(steps) + 1}: Linear check at index {i} ({arr[i]}).")
        if arr[i] == target:
            return i, steps
    return -1, steps


RUNNERS = {
    'linear': linear_search,
    'binary': binary_search,
    'ternary': ternary_search,
    'exponential': exponential_search,
    'interpolation': interpolation_search,
    'jump': jump_search,
}


def handle(form):
    raw_numbers = form.get('numbers', '')
    raw_target = form.get('target', '')
    algo = form.get('algorithm', 'linear')
    if algo not in ALGORITHMS:
        algo = 'linear'

    context = {
        'search_input': raw_numbers,
        'search_target': raw_target,
        'search_algo': algo,
    }
    try:
        nums = parse_numbers(raw_numbers)
        target = _parse_target(raw_target)
        name, complexity, needs_sorted = ALGORITHMS[algo]
        working = sorted(nums) if needs_sorted else list(nums)
        index, steps = RUNNERS[algo](working, target)
        context['search_result'] = {
            'name': name,
            'complexity': complexity,
            'sorted_used': needs_sorted,
            'array': working,
            'target': target,
            'index': index,
            'steps': steps,
        }
    except ValueError as err:
        context['search_error'] = str(err)
    return context


def state():
    return {'search_algorithms': [(k, v[0], v[1]) for k, v in ALGORITHMS.items()]}