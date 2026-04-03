def array_diff(a: list, b: list) -> list:
    """Решение для Задачи 1"""
    b_set = set(b)
    result = [element for element in a if element not in b_set]
    return result

def sum_pairs(nums: list, sum: int) -> list:
    """Решение для Задачи 2"""
    seen = set()
    for num in nums:
        complement = sum - num
        if complement in seen:
            return [complement, num]
        seen.add(num)
    return None

def remove_duplicate_ids(obj: dict) -> dict:
    """Решение для Задачи 3"""
    sorted_keys = sorted(obj.keys(), key=int)
    used = set()
    result = {}
    for key in reversed(sorted_keys):
        items = obj[key]
        seen_in_current = set()
        cleaned = []
        for item in items:
            if item not in used and item not in seen_in_current:
                cleaned.append(item)
                seen_in_current.add(item)
        used.update(cleaned)
        result[key] = cleaned
    return result
        
        

# В данной функции определите самостоятельно, что она принимает, а что возвращает
def lazy(n):
    """Решение для Задачи 4"""
    def decorator(func):
        counter = 0
        def wrapper(*args, **kwargs):
            nonlocal counter
            counter += 1
            if n == 1:
                return func(*args, **kwargs)
            elif n == -1:
                return None
            elif n > 1:
                if (counter - 1) % n == 0:
                    return func(*args, **kwargs)
                else:
                    return None
            else:  
                if counter % abs(n) == 0:
                    return None
                else:
                    return func(*args, **kwargs)
        return wrapper
    return decorator




