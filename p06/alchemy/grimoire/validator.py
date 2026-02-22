def validate_ingredients(ingredients: str) -> str:
    valid_elements = {"fire", "water", "earth", "air"}
    tokens = ingredients.split()
    for token in tokens:
        if token.lower() not in valid_elements:
            return f"{ingredients} - INVALID"
    return f"{ingredients} - VALID"
