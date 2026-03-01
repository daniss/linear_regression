import os
import json

def estimate_price(mileage, theta0, theta1):
    return theta0 + (theta1 * mileage)

def load_thetas():
    theta0 = 0.0
    theta1 = 0.0
    if os.path.exists("thetas.json"):
        with open("thetas.json", "r") as f:
            data = json.load(f)
            theta0 = data.get("theta0", 0.0)
            theta1 = data.get("theta1", 0.0)
    return theta0, theta1

def main():
    theta0, theta1 = load_thetas()
    try:
        mileage = float(input("Enter mileage: "))
        if mileage < 0:
            print("Mileage cannot be negative.")
            return
    except ValueError:
        print("Invalid input. Please enter a number.")
        return
    price = estimate_price(mileage, theta0, theta1)
    print(f"Estimated price for {mileage:.0f} km: {price:.2f}")

if __name__ == "__main__":
    main()
