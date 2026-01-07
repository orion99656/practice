from worker import WORKER
from datetime import datetime


def create_sample_workers():
    sample_data = [
        ("Иванов И.И.", "Проректор по учебной работе", 2015),
        ("Петров А.С.", "Декан факультета IT", 2018),
        ("Сидорова М.К.", "Заведующий кафедрой экономики", 2017),
        ("Козлов Д.В.", "Профессор", 2016),
        ("Смирнов П.А.", "Доцент", 2019),
        ("Федорова Е.Л.", "Старший преподаватель", 2020),
        ("Никитин О.Р.", "Преподаватель", 2021),
        ("Орлова Т.М.", "Научный сотрудник", 2019),
        ("Белов С.Н.", "Менеджер учебного отдела", 2022),
        ("Григорьева И.П.", "Специалист по работе с абитуриентами", 2023),
        ("Дмитриев К.А.", "IT-специалист", 2020),
        ("Соколова Л.В.", "Маркетолог", 2021),
        ("Павлов М.С.", "Бухгалтер", 2018),
        ("Александрова Н.Д.", "Юрисконсульт", 2017),
        ("Фролов В.Г.", "Системный администратор", 2016),
        ("Тихонова О.И.", "HR-специалист", 2019),
        ("Максимов Р.Т.", "Лаборант", 2022),
        ("Захарова Ю.Е.", "Библиотекарь", 2020),
        ("Кузьмин А.Б.", "Координатор онлайн-программ", 2021),
        ("Владимирова С.К.", "Методист", 2019)
    ]

    workers = []
    for data in sample_data:
        worker = WORKER(data[0], data[1], data[2])
        workers.append(worker)
    return workers

def main():
    workers = create_sample_workers()
    current_year = datetime.now().year

    print('Поиск сотрудников университета "СИНЕРГИЯ"')
    print("=" * 45)

    try:
        min_experience = int(input("Введите минимальный стаж работы (в годах): "))

        found = False
        print(f"\nСотрудники со стажем более {min_experience} лет:")
        print("-" * 60)

        for worker in workers:
            experience = worker.get_experience(current_year)
            if experience > min_experience:
                print(f"{worker.get_full_name()} - {worker.get_position()} (стаж: {experience} лет)")
                found = True

        if not found:
            print("Сотрудников с таким стажем не найдено.")

    except ValueError:
        print("Ошибка: введите целое число!")


if __name__ == "__main__":
    main()

