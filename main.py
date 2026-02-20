import numpy as np
import matplotlib.pyplot as plt

def main():
    # 2つの座標を標準入力から取得
    x1, y1 = map(float, input("座標1を入力してください（x1, y1）: ").split())
    x2, y2 = map(float, input("座標2を入力してください（x2, y2）: ").split())

    # 3つ目の座標を計算
    x3 = (x1 + x2) / 2 + (y2 - y1) * np.sqrt(3) / 2
    y3 = (y1 + y2) / 2 - (x2 - x1) * np.sqrt(3) / 2

    # 座標を表示
    print("座標3: ({}, {})".format(x3, y3))

    # 描画
    plt.figure()
    plt.plot([x1, x2, x3, x1], [y1, y2, y3, y1], 'ro-')
    plt.axis('equal')
    plt.show()


if __name__ == "__main__":
    main()
