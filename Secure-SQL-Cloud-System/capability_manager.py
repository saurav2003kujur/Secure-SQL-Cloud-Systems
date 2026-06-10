import secrets

def generate_capability():
    """
    Generate a secure capability code.
    Example: CAP-9F7A4B2D8C1E5A7F
    """
    return "CAP-" + secrets.token_hex(8).upper()


# Test the function
if __name__ == "__main__":
    print("Generated Capability Code:")
    print(generate_capability())