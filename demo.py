from user_input_validator import UserInputValidator

validator1 = UserInputValidator()
validator2 = UserInputValidator()

values1 = ["10", "0", "-5", "25", "hello"]
values2 = ["3", "7", "0", "-2", "abc"]

result1 = validator1.validate_positive_integers(values1)
result2 = validator2.validate_positive_integers(values2)

validator1.display_result(result1)
validator2.display_result(result2)