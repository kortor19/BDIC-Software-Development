# Health Management System
# Demonstrates: variables, data types, operators, loops, functions, dictionaries

def enter_bio_data():
    """Collect user bio data"""
    bio_data = {}
    bio_data["name"] = input("Enter your name: ")
    bio_data["age"] = int(input("Enter your age: "))
    bio_data["gender"] = input("Enter your gender (Male/Female): ")
    bio_data["phone_number"] = input("Enter your phone number: ")
    bio_data["marital_status"] = input("Enter your marital status: ")
    bio_data["address"] = input("Enter your address: ")
    bio_data["state_of_origin"] = input("Enter your state of origin: ")
    bio_data["state_of_residence"] = input("Enter your state of residence: ")
    bio_data["next_of_kin"] = input("Enter your next of kin: ")
    bio_data["weight"] = float(input("Enter your weight (kg): "))
    bio_data["height"] = float(input("Enter your height (m): "))
    return bio_data


def calculate_bmi(weight, height):
    """Calculate BMI and provide feedback"""
    bmi = weight / (height ** 2)
    if bmi < 18.5:
        feedback = "Underweight"
    elif 18.5 <= bmi < 25:
        feedback = "Normal weight"
    elif 25 <= bmi < 30:
        feedback = "Overweight"
    else:
        feedback = "Obese"
    return bmi, feedback


def request_test_parameters():
    """Request test results from user"""
    tests = {}
    tests["blood_pressure"] = int(input("Enter your blood pressure (systolic (top value)): "))
    tests["sugar_level"] = float(input("Enter your sugar level (mmol/L): "))
    return tests


def assign_drugs(tests):
    """Assign drugs based on test parameters using a dictionary"""
    drug_recommendations = []

    # Rules (example)
    if tests["blood_pressure"] > 140:
        drug_recommendations.append("Amlodipine (for high BP)")
    elif tests["blood_pressure"] < 90:
        drug_recommendations.append("Salt tablets (for low BP)")

    if tests["sugar_level"] > 7.0:
        drug_recommendations.append("Metformin (for high sugar)")
    elif tests["sugar_level"] < 4.0:
        drug_recommendations.append("Glucose tablets (for low sugar)")

    return drug_recommendations


def main():
    print("=== Welcome to the Health Management System (My-Ortwer) ===")

    # Step 1: Enter bio data
    user = enter_bio_data()

    # Step 2: BMI Calculation
    bmi, feedback = calculate_bmi(user["weight"], user["height"])
    print(f"\nHello {user['name']}! Your BMI is {bmi:.2f}, which is considered {feedback}.")

    # Step 3: Test Parameters
    tests = request_test_parameters()

    # Step 4: Assign Drugs
    drugs = assign_drugs(tests)
    if drugs:
        print("\nRecommended Drugs:")
        for drug in drugs:
            print(f"- {drug}")
    else:
        print("\nNo drugs needed. Keep up the good health!")

    print("\n=== Thank you for using the system ===")


# Run program
if __name__ == "__main__":
    main()
