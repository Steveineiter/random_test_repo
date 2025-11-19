FOO = "bar"


def fuck_yeah(oida: int = 2):
    """
    This function prints the multiplication of a constant FOO with an integer parameter 'oida'. If no argument is provided, it defaults to 2.

    Args:
        oida (int): The input integer which multiplies the constant FOO. Defaults to 2.

    Returns:
        None: This function does not return a value but prints out the result directly.

    Raises:
        TypeError: If 'oida' is not an integer, it raises a TypeError.

    Note:
        - Ensure that constant FOO has been defined in the scope of this function before using it.
          This could be done at the start of your script or inside another function if needed.
    """
    print(FOO * oida)


# Function which takes a double and returns the message "you entered: double"
def process_double(number: float) -> str:
    try:
        return f"You entered: {number}"
    except Exception as e:
        return "Invalid input, please enter a double."
