def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except (TypeError, IndexError, ValueError) as e:
            print(e)
            return "Enter the argument for the command"

    return inner