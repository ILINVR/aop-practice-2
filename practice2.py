# 1 task
number = [34, 10, 98, 20, 76]
n = len(number)
for i in range(n - 1):
    for j in range(n - 1 - i):
        if number[j] > number[j + 1]:
            number[j], number[j + 1] = number[j + 1], number[j]

print(f"Завдання 1: {number}")


# 2 task

def binary_search(arr, target):
    left = 0
    right = len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


arr = number

print(f"Завдання 2: index 76 => {binary_search(arr, 76)};index 50 => {binary_search(arr, 50)}")

# 3 task

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'F'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}


def bfs(graph, start):
    visited = set()
    queue = [start]
    result = []

    visited.add(start)

    while len(queue) > 0:
        vertex = queue.pop(0)
        result.append(vertex)

        for neighbor in graph[vertex]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return result


print(f"Завдання 3: {bfs(graph, 'A')}")