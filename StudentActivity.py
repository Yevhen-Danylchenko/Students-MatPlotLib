import matplotlib.pyplot as plt
import numpy as np

class StudentActivity:
    def __init__(self, name, listOfGrades, listOfMonthlyAtendance, dictActivity):
        self.name = name
        self.listOfGrades = listOfGrades
        self.listOfMonthlyAtendance = listOfMonthlyAtendance
        self.dictActivity = dictActivity

    def plot_combined_chart(self):
        months = list(range(1, len(self.listOfMonthlyAtendance) + 1))
        avg_grades = [np.mean(month_grades) if month_grades else 0 for month_grades in self.listOfGrades]

        fig, ax1 = plt.subplots(figsize=(10, 6))

        # Лінія: середня оцінка
        ax1.plot(months, avg_grades, color='blue', marker='o', label='Average Grade')
        ax1.set_xlabel('Month')
        ax1.set_ylabel('Average Grade', color='blue')
        ax1.tick_params(axis='y', labelcolor='blue')

        # Стовпчики: відвідуваність
        ax2 = ax1.twinx()
        ax2.bar(months, self.listOfMonthlyAtendance, alpha=0.6, color='gray', label='Attendance')
        ax2.set_ylabel('Attendance', color='gray')
        ax2.tick_params(axis='y', labelcolor='gray')

        # Точковий графік: Активність
        if self.dictActivity:
            activity_names = list(self.dictActivity.keys())
            activity_counts = list(self.dictActivity.values())
            colors = plt.cm.tab10(np.linspace(0, 1, len(activity_names)))
            for i, (name, count) in enumerate(zip(activity_names, activity_counts)):
                ax2.scatter([months[-1] + 1 + i], [count], color=colors[i], label=f'{name} ({count})', s=100)


        fig.legend(loc='upper left', bbox_to_anchor=(0.1, 0.9))
        plt.title(f'Performance Overview: {self.name}')
        plt.tight_layout()
        plt.show()

    def calculate_bonus_points(self, group_average_attendance):
        bonus_from_activities = sum(self.dictActivity.values()) * 1.0
        bonus_from_attendance = sum(
            max(0, self_att - group_average_attendance)
            for self_att in self.listOfMonthlyAtendance
        ) * 0.5
        total_bonus = bonus_from_activities + bonus_from_attendance
        return round(total_bonus, 2)