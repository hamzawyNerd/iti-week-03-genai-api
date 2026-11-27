import math





def calculate_cost(input_tokens, output_tokens, input_price, output_price):

    token_values = {
        "input_tokens": input_tokens,
        "output_tokens": output_tokens
    }

    price_values = {
        "input_price": input_price,
        "output_price": output_price
    }

    # Validate token counts
    for name, value in token_values.items():

        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError(f"{name} must be an integer")

        if value < 0:
            raise ValueError(f"{name} cannot be negative")

    # Validate prices
    for name, value in price_values.items():

        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise TypeError(f"{name} must be a number")

        if not math.isfinite(value):
            raise ValueError(f"{name} must be finite")

        if value < 0:
            raise ValueError(f"{name} cannot be negative")

    input_cost = (input_tokens / 1_000_000) * input_price

    output_cost = (output_tokens / 1_000_000) * output_price

    return input_cost + output_cost
