print("====================================")
print("  Personalized Skincare Advisor     ")
print("====================================")

def get_yes_no(question):
    while True:
        ans = input(question).strip().lower()
        if ans in ["yes", "y"]:
            return "yes"
        elif ans in ["no", "n"]:
            return "no"
        else:
            print("Please enter yes or no")

while True:

    print("\nAnswer a few questions:")

    # ---- SKIN TYPE ----
    oil = get_yes_no("Does your face feel oily after few hours? ")
    dry = get_yes_no("Does your skin feel dry or tight? ")
    sensitive = get_yes_no("Is your skin sensitive? ")

    if oil == "yes" and dry == "no":
        skin_type = "Oily"
    elif dry == "yes" and oil == "no":
        skin_type = "Dry"
    else:
        skin_type = "Combination"

    # ---- ACNE TYPE ----
    pain = get_yes_no("Are your pimples painful? ")
    pus = get_yes_no("Do they contain pus? ")
    small = get_yes_no("Are they small bumps under skin? ")

    if pain == "no" and pus == "no" and small == "no":
        acne_type = "No Acne"

    elif small == "yes" and pain == "no":
        acne_type = "Closed Comedones"

    elif pain == "yes" and pus == "no":
        acne_type = "Papules"

    elif pus == "yes":
        acne_type = "Pustules"

    else:
        acne_type = "Mild Acne"

    # ---- SEVERITY ----
    if acne_type == "No Acne":
        severity = "None"
    else:
        while True:
            severity = input("Acne severity (mild/moderate/severe): ").strip().lower()
            if severity in ["mild", "moderate", "severe"]:
                break
            else:
                print("Please enter mild/moderate/severe")

    # ---- OUTPUT ----
    print("\n====================================")
    print("        YOUR SKIN ANALYSIS          ")
    print("====================================")

    print(f"\nSkin Type : {skin_type}")
    print(f"Acne Type : {acne_type}")
    print(f"Severity  : {severity}")

    # ---- DAY ROUTINE ----
    print("\n--- DAY SKINCARE ROUTINE ---")

    if skin_type == "Oily":
        print("Facewash   : Salicylic Acid Cleanser")
        print("Moisturizer: Oil-free Gel")
        print("Sunscreen  : Matte SPF 50")

        if acne_type != "No Acne":
            print("Serum      : Niacinamide / Salicylic Acid (for acne)")
        else:
            print("Serum      : Niacinamide (for oil control)")

    elif skin_type == "Dry":
        print("Facewash   : Hydrating Cleanser")
        print("Moisturizer: Cream-based")
        print("Sunscreen  : Hydrating SPF 50")

        if acne_type != "No Acne":
            print("Serum      : Gentle Niacinamide")
        else:
            print("Serum      : Hyaluronic Acid")

    else:
        print("Facewash   : Gentle Cleanser")
        print("Moisturizer: Light Gel")
        print("Sunscreen  : Lightweight SPF 50")

        if acne_type != "No Acne":
            print("Serum      : Niacinamide")
        else:
            print("Serum      : Basic hydration serum")

    # ---- NIGHT ROUTINE ----
    print("\n--- NIGHT SKINCARE ROUTINE ---")
    print("Step 1: Double Cleansing")
    print("Why: Removes dirt, oil, and sunscreen effectively")
    print("Step 2: Use Facewash")
    print("Step 3: Apply Serum")
    print("Step 4: Apply Moisturizer")

    # ---- ACNE CARE ----
    print("\n--- ACNE CARE ---")

    if acne_type == "No Acne":
        print("No acne detected. Maintain healthy skincare routine.")

    elif acne_type == "Closed Comedones":
        print("Use Salicylic Acid (helps unclog pores)")

    elif acne_type == "Papules":
        print("Use Niacinamide (reduces inflammation)")

    elif acne_type == "Pustules":
        print("Use mild OTC spot treatment")

    else:
        print("Maintain basic acne care")

    # ---- SEVERITY ADVICE ----
    if severity == "severe":
        print("\n⚠ Consult a dermatologist")
    elif severity == "moderate":
        print("Tip: Stay consistent with routine")
    elif severity == "mild":
        print("Tip: Maintain basic care")

    # ---- GENERAL TIPS ----
    print("\n--- IMPORTANT SKINCARE TIPS ---")
    print("- Wash face only twice a day")
    print("- Wash gently, avoid harsh scrubbing")
    print("- Avoid touching your face frequently")

    if sensitive == "yes":
        print("- Use tissue instead of towel (better hygiene)")

    print("- Do double cleansing at night")
    print("- Use non-comedogenic products")

    print("\n--- WHAT TO AVOID ---")
    print("- Avoid harsh scrubs")
    print("- Avoid overusing products")
    print("- Avoid picking pimples")

    # ---- SAVE REPORT ----
    with open("report.txt", "w") as f:
        f.write("Skin Analysis Report\n")
        f.write("----------------------\n")
        f.write(f"Skin Type: {skin_type}\n")
        f.write(f"Acne Type: {acne_type}\n")
        f.write(f"Severity: {severity}\n")

    print("\n✔ Report saved as report.txt")

    print("\n⚠ Note: This is not medical advice")
    print("Future Scope: Can be upgraded using AI")

    print("\n✨ Your personalized skincare is ready!")

    # ---- LOOP ----
    again = input("\nDo you want to run again? (yes/no): ").strip().lower()
    if again not in ["yes", "y"]:
        print("Exiting program...")
        break