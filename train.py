import csv
import json

def load_data(filename):
    mileages = []
    prices = []
    with open(filename, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            mileages.append(float(row["km"]))
            prices.append(float(row["price"]))
    return mileages, prices

def estimate_price(mileage, theta0, theta1):
    return theta0 + (theta1 * mileage)

def train(mileages, prices, learning_rate, iterations):
    theta0 = 0.0
    theta1 = 0.0
    m = len(mileages)

    min_km = min(mileages)
    max_km = max(mileages)
    range_km = max_km - min_km
    norm_mileages = [(km - min_km) / range_km for km in mileages]

    min_price = min(prices)
    max_price = max(prices)
    range_price = max_price - min_price
    norm_prices = [(p - min_price) / range_price for p in prices]

    for _ in range(iterations):
        tmp_theta0 = learning_rate * (1 / m) * sum(
            estimate_price(norm_mileages[i], theta0, theta1) - norm_prices[i]
            for i in range(m)
        )
        tmp_theta1 = learning_rate * (1 / m) * sum(
            (estimate_price(norm_mileages[i], theta0, theta1) - norm_prices[i]) * norm_mileages[i]
            for i in range(m)
        )
        theta0 -= tmp_theta0
        theta1 -= tmp_theta1

    real_theta1 = range_price * theta1 / range_km
    real_theta0 = min_price + range_price * theta0 - real_theta1 * min_km

    return real_theta0, real_theta1

def save_thetas(theta0, theta1):
    with open("thetas.json", "w") as f:
        json.dump({"theta0": theta0, "theta1": theta1}, f)

def main():
    mileages, prices = load_data("data.csv")
    learning_rate = 0.5
    iterations = 1000
    theta0, theta1 = train(mileages, prices, learning_rate, iterations)
    save_thetas(theta0, theta1)
    print(f"Training complete.")
    print(f"theta0 = {theta0:.4f}")
    print(f"theta1 = {theta1:.4f}")

if __name__ == "__main__":
    main()
