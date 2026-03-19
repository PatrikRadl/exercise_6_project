import matplotlib.pyplot as plt

def draw_data(circle_1, circle_2):
    fig, ax = plt.subplots()

    c1 = plt.Circle((circle_1["x"], circle_1["y"]), circle_1["r"], fill=True, color="blue")
    c2 = plt.Circle((circle_2["x"], circle_2["y"]), circle_2["r"], fill=True, color="red")

    ax.add_patch(c1)
    ax.add_patch(c2)

    max_range = max(circle_1["x"] + circle_1["r"], circle_2["x"] + circle_2["r"], abs(circle_1["x"] - circle_1["r"]), abs(circle_2["x"] - circle_2["r"]))

    ax.set_xlim(-max_range - 1, max_range + 1)
    ax.set_ylim(-max_range - 1, max_range + 1)

    ax.set_aspect("equal")
    plt.show()

if __name__ == "__main__":
    circle_1 = {"x": 0, "y": 0, "r": 5}
    circle_2 = {"x": 6, "y": 0, "r": 5}

    draw_data(circle_1, circle_2)
