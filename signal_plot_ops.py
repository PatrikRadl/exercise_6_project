import matplotlib.pyplot as plt

def load_signal_from_text(path):
    values = []

    with open(path, "r") as file:
        for line in file:
            line = line.strip()
            if line != "":
                values.append(float(line))

    return values

def signal_min(values):
    return min(values)

def signal_max(values):
    return max(values)

def signal_avg(values):
    return sum(values) / len(values)

def plot_signal(values):
    plt.plot(values)
    plt.show()


if __name__ == "__main__":
    data = load_signal_from_text("ekg_signal.txt")

    print("Min:", signal_min(data))
    print("Max:", signal_max(data))
    print("Avg:", signal_avg(data))

    plot_signal(data)