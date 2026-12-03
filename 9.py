from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC

digits = load_digits()
best_seed = None
best_score = 0
for seed in range(100):
    X_train, X_test, y_train, y_test = train_test_split(
        digits.data, digits.target, test_size=0.2, random_state=seed
    )
    
    model = SVC()
    model.fit(X_train, y_train)
    score = model.score(X_test, y_test)

    if score > best_score:
        best_score = score
        best_seed = seed

print(f"Лучший random_state: {best_seed}, Точность: {best_score * 100:.2f}%")