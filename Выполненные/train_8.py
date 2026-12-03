'''
from sklearn.datasets import load_digits

digits = load_digits()

print("Сколько всего картинок:", len(digits.data))
print("Сколько чисел в одной картинке:", len(digits.data[0]))
print("Правильный ответ для первой картинки:", digits.target[0])
print("Первые 10 чисел первой картинки:", digits.data[0][:10])

# Выводим 8-ю картинку в виде квадрата 8x8 чисел (0 - пусто, 16 - жирно)
for row in digits.images[8]:
  print(" ".join(f"{int(val):2d}" for val in row))

print("На самом деле это цифра:", digits.target[8])

from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split

digits = load_digits()
X = digits.data
y = digits.target

# 80% идёт в обучение (train), 20% — в проверку (test)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Картинок для учёбы:", len(X_train))
print("Картинок для проверки:", len(X_test))
print("Первые 5 ответов из теста:", y_test[:5])

from sklearn.datasets import load_digits
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

# 1. Берём данные и делим на учебник (80%) и экзамен (20%)
digits = load_digits()
X_train, X_test, y_train, y_test = train_test_split(
    digits.data, digits.target, test_size=0.2, random_state=42
)

# 2. Создаём модель ("Метод ближайших соседей")
model = KNeighborsClassifier()

# 3. Учим модель на учебнике
model.fit(X_train, y_train)

# 4. Заставляем угадывать картинки с экзамена (ответы y_test НЕ даём!)
y_pred = model.predict(X_test)

# 5. Считаем процент совпадений (точность)
tochnost = accuracy_score(y_test, y_pred)

print("Первые 10 догадок модели:   ", y_pred[:10])
print("Первые 10 настоящих ответов:", y_test[:10])
print(f"Точность: {tochnost * 100:.2f}%")
'''
