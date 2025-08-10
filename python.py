# Создание словаря студентов с оценками
students = {
    "Алексей": {"math": 80, "science": 70, "history": 90},
    "Мария": {"math": 85, "science": 75, "history": 92},
    "Иван": {"math": 78, "science": 82, "history": 88},
    "Анна": {"math": 92, "science": 80, "history": 85}
}

# Подсчет среднего балла по каждому предмету
def calculate_average(scores):
    averages = {}
    for subject in scores[next(iter(scores))]:
        averages[subject] = sum(student[subject] for student in scores.values()) / len(scores)
    return averages

averages = calculate_average(students)
print(f"Средний балл по предметам: {averages}")
print("the end")
