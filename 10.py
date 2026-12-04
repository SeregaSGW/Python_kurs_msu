import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC

data = pd.read_csv("winequality-red.csv")

X = data.drop("quality", axis = 1)
Y = data["quality"]

x_train, x_test, y_train, y_test = train_test_split(
        X, Y, test_size=0.2, shuffle=False
    )

model = SVC()
model.fit(x_train, y_train)

pred = model.predict(x_test)
score = (abs(pred - y_test) <= 1).mean()

print(f"Точность до 1 балла: {score * 100:.2f}%")
