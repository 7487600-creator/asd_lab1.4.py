class Student:
    def __init__(self, surname, total_classes, missed_classes):
        self.surname = surname
        self.total_classes = total_classes
        self.missed_classes = missed_classes

    def get_ratio(self):
        if self.total_classes == 0:
            return 0
        return self.missed_classes / self.total_classes

    def __str__(self):
        return f"{self.surname:<15} | Всього: {self.total_classes:<3} | Пропущено: {self.missed_classes:<3} | Коефіцієнт: {self.get_ratio():.2f}"


def insertion_sort(arr):
    for i in range(1, len(arr)):
        key_item = arr[i]
        j = i - 1
        
        while j >= 0 and arr[j].get_ratio() > key_item.get_ratio():
            arr[j + 1] = arr[j]
            j -= 1
            
        arr[j + 1] = key_item


if __name__ == "__main__":
    students = [
        Student("Іванов", 100, 20),   
        Student("Шевченко", 120, 10), 
        Student("Коваленко", 80, 40), 
        Student("Сидоренко", 90, 5)   
    ]

    print("--- Масив ДО сортування ---")
    for s in students:
        print(s)

    insertion_sort(students)

    print("\n--- Масив ПІСЛЯ сортування (Вставкою) ---")
    for s in students:
        print(s)
