import alchemy
import alchemy.elements

print("\n=== Sacred Scroll Mastery ===\n")

print("Testing direct module access:")

for func in ["create_fire", "create_water", "create_earth", "create_air"]:
    try:
        result = getattr(alchemy.elements, func)()
        print(f"alchemy.elements.{func}(): {result}")
    except AttributeError:
        print(f"alchemy.{func}(): AttributeError - not exposed")

print("Testing package-level access (controlled by __init__.py):")
for func in ["create_fire", "create_water", "create_earth", "create_air"]:
    try:
        result = getattr(alchemy, func)()
        print(f"alchemy.{func}(): {result}")
    except AttributeError:
        print(f"alchemy.{func}(): AttributeError - not exposed")

print("\nPackage metadata:")
print(f"Version: {alchemy.__version__}")
print(f"Author: {alchemy.__author__}")
