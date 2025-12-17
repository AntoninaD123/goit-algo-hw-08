import heapq

def minimize_cable_cost(lengths):
    """
    lengths: список довжин кабелів
    повертає мінімальні загальні витрати на об'єднання кабелів
    """
    if not lengths:
        return 0

    # Створюємо мінімальну купу з усіх кабелів
    heapq.heapify(lengths)

    total_cost = 0

    # поки в купі більше одного елемента
    while len(lengths) > 1:
        # витягаємо два найкоротші кабелі
        first = heapq.heappop(lengths)
        second = heapq.heappop(lengths)

        # вартість їх з'єднання
        cost = first + second
        total_cost += cost

        # додаємо новий кабель назад у купу
        heapq.heappush(lengths, cost)

    return total_cost

# Приклад використання:
cables = [8, 4, 6, 12]
min_cost = minimize_cable_cost(cables)
print("Мінімальні загальні витрати:", min_cost)
