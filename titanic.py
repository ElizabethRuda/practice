"""
Scenario 2 – Titanic Survival
(Этот блок — описание задачи, его можно не переводить построчно.)
"""

# ----- 1. Импорт библиотек -----
import pandas as pd          # библиотека для работы с таблицами и CSV
import numpy as np           # работа с числами и массивами
import matplotlib.pyplot as plt  # библиотека для построения графиков

from sklearn.model_selection import train_test_split  # разделение данных на train/test
from sklearn.linear_model import LogisticRegression    # модель логистической регрессии


# ----- 2. Загрузка данных -----
titanic = pd.read_csv("Titanic-Dataset.csv")  # загружаем CSV-файл с данными


# ----- 3. Оставляем только нужные столбцы -----
columns_of_interest = ["Survived", "Pclass", "Sex", "Age", "SibSp", "Parch"]  # список нужных колонок
data = titanic[columns_of_interest].copy()  # создаём копию только с этими колонками


# ----- 4. Предобработка данных -----

# Преобразуем пол в число: male = 0, female = 1
data["Sex"] = data["Sex"].map({"male": 0, "female": 1})

# Заполняем пропуски возраста медианой внутри группы (класс + пол)
data["Age"] = data.groupby(["Pclass", "Sex"])["Age"].transform(
    lambda group: group.fillna(group.median())  # заменяем NaN на медиану
)

# Удаляем строки с пропусками (если вдруг остались)
data = data.dropna(subset=["Survived", "Pclass", "Sex", "Age", "SibSp", "Parch"])


# ----- 5. Разделяем данные на X (фичи) и y (цель) -----

# X — таблица факторов, которые будут влиять на прогноз
X = data[["Pclass", "Sex", "Age", "SibSp", "Parch"]]

# y — то, что мы предсказываем (0 = умер, 1 = выжил)
y = data["Survived"]


# ----- 6. Разделяем на train и test -----
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
# test_size=0.2 → 20% данных — на тест
# random_state=42 → фиксированный результат
# stratify=y → сохраняем пропорцию выживших/невыживших


# ----- 7. Обучаем модель логистической регрессии -----
log_reg_model = LogisticRegression(max_iter=1000)  # создаём модель
log_reg_model.fit(X_train, y_train)  # обучаем модель на тренировочных данных

# Выводим точность на train и test
print("Training accuracy:", log_reg_model.score(X_train, y_train))
print("Test accuracy:    ", log_reg_model.score(X_test, y_test))


# ----- 8. Функция для прогнозирования -----
def survival_probability(pclass: int, sex: str, age: float,
                         sibsp: int, parch: int) -> float:
    """
    Функция возвращает вероятность выживания пассажира.
    """

    # Переводим sex в числовой код (как в данных)
    sex_code = 1 if sex.lower() == "female" else 0

    # Формируем массив признаков в нужной форме (1 строка, 5 столбцов)
    features = np.array([[pclass, sex_code, age, sibsp, parch]])

    # predict_proba возвращает два значения:
    # [вероятность умереть, вероятность выжить]
    probability_survived = log_reg_model.predict_proba(features)[0, 1]

    return probability_survived  # возвращаем вероятность выживания


# ----- 9. Пример использования функции -----
example_prob = survival_probability(
    pclass=1, sex="female", age=25, sibsp=0, parch=0
)  # пример пассажира
print(f"Example passenger survival probability: {example_prob:.3f}")  # печатаем результат


# ----- 10. График: вероятность выжить по полу и классу -----

# Считаем среднюю долю выживших в каждой группе (Sex + Pclass)
survival_rates = data.groupby(["Sex", "Pclass"])["Survived"].mean().unstack()

# Строим столбчатую диаграмму
survival_rates.plot(kind="bar")  # тип графика — бар-чарт
plt.ylabel("Proportion survived")  # подпись оси Y
plt.title("Titanic survival rate by sex and passenger class")  # заголовок графика
plt.xticks(rotation=0)  # делаем подписи горизонтальными
plt.tight_layout()  # аккуратная компоновка
plt.show()  # показываем график

# Интерпретация (комментарий):
# Женщины (1) выживали чаще, чем мужчины (0)
# Пассажиры первого класса выживали чаще остальных
# Это согласуется с историческими данными: "women and children first"