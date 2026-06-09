applicant = {
    "name": input("Enter name: "),
    "age": int(input("Enter age: ")),
    "gender": input("Enter gender (M for male, F for female): ").upper()
}

if applicant["age"] < 18 or applicant["age"] > 50:
    print(f"{applicant['name']} you're not eligible for employment")

elif applicant["gender"] == 'M':
    if applicant["age"] < 25:
        print("place of work: customer care department")
    elif applicant["age"] < 45:
        print("place of work: engineering department")
    else:
        print("place of work: security department")

elif applicant["gender"] == 'F':
    if applicant["age"] < 31:
        print("place of work: customer care department")
    else:
        print("place of work: Administration department")
    
else:
    print("invalid input")