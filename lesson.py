def greet(name):
    print(f"Hello, {name}!")


def calculate_average(numbers):
    if not numbers:
        return 0

    return sum(numbers) / len(numbers)


def predict_result(age, experience):
    score = age * 0.3 + experience * 2

    if score >= 20:
        return "High probability"

    return "Low probability"


def main():
    name = "Kirill"

    ages = [20, 25, 30, 35, 40]

    greet(name)

    average_age = calculate_average(ages)
    print(f"Average age: {average_age}")

    prediction = predict_result(age=30, experience=5)
    print(f"Prediction: {prediction}")
    print('lalala')
    print ("hahaha")
if __name__ == "__main__":
    main()