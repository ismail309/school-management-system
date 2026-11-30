def prompt_until_valid(prompt, validator) -> str | int | bool | None:
    while True:
        try:
            value = input(prompt).strip()
            return validator(value)

        except ValueError as ex:
            print(ex)
