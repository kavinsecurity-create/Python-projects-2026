risk_level = 1

while risk_level > 0 :

    system = input("Is the condition (normal/suspicious/critical):").lower()

    

    if system == "normal":
        print("No change")

    if system == "suspicious":
        risk_level += 1
        print(f"Risk level is :{risk_level}")

    if system == "critical":
        risk_level += 2
        print(f"Risk level is :{risk_level}")

    if risk_level > 5:
            print("🚨 Incident requires immediate response")
            break