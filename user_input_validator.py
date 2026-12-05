class UserInputValidator:

    def validate_positive_integers(self, values):
        result = []

        for value in values:
            if value.isdigit() and int(value) > 0:
                result.append(int(value))

        return result

    def display_result(self, result):
        print(f"Validation completed. Valid numbers: {result}")