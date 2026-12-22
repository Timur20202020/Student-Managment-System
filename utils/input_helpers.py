

def get_valid_input(prompt, validator, error_message):
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Please enter a number")
            continue

        if not validator(value):
            print(error_message)
            continue

        return value
