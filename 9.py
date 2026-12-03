from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC

digits = load_digits()
X_train, X_test, y_train, y_test = train_test_split(
    digits.data, digits.target, test_size=0.2, random_state=115
)

model = SVC()
model.fit(X_train, y_train)

tochnost = model.score(X_test, y_test)
print(f"Точность: {tochnost * 100:.2f}%")