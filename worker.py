class WORKER:
    def __init__(self, full_name="", position="", year_hired=2023):
        self.full_name = full_name
        self.position = position
        self.year_hired = year_hired

    # Методы изменения полей
    def set_full_name(self, name):
        self.full_name = name

    def set_position(self, pos):
        self.position = pos

    def set_salary(self, sal):
        self.salary = sal

    def set_year_hired(self, year):
        self.year_hired = year

    # Методы отображения полей
    def get_full_name(self):
        return self.full_name

    def get_position(self):
        return self.position

    def get_salary(self):
        return self.salary

    def get_year_hired(self):
        return self.year_hired

    def get_experience(self, current_year=2026):
        return current_year - self.year_hired

    def display_info(self):
        print(f"ФИО: {self.full_name}")
        print(f"Должность: {self.position}")
        print(f"Год приема: {self.year_hired}")
        print(f"Стаж: {self.get_experience()} лет")
        print("-" * 30)

    # Деструктор
    def __del__(self):
        pass

