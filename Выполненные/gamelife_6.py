import numpy as np
import matplotlib.pyplot as plt

X = 16
Y = 16
TACTS = 25
ALIVE = 1
DIED = 0

domain = np.random.randint(0,2, size=(X,Y))

def c_neigh(net, x, y):
    count = 0
    for dx in (-1,0,1):
        for dy in (-1,0,1):
            if dx == 0 and dy == 0:
              continue
            nx = x + dx
            ny = y + dy
            if 0 <= nx < X and 0 <= ny < Y:
                count += net[nx][ny]
    return count

def create_game(net):
    new_net = np.zeros((X, Y))
    for x in range(X):
        for y in range(Y):
            cage = net[x, y]
            neigh = c_neigh(net, x, y)

            if cage == ALIVE and (neigh == 2 or neigh == 3):
                new_net[x, y] = ALIVE
            elif cage == DIED and neigh == 3:
                new_net[x, y] = ALIVE
            else:
                new_net[x, y] = DIED

    return new_net

for i in range(TACTS):
    domain = create_game(domain)
    plt.clf()
    plt.imshow(domain, cmap = "binary")
    plt.pause(0.25) #Без этого цикл сразу переходил к концу. Об этой команде я не знал. Подсказал ИИ :/
plt.show()