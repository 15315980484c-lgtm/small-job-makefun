import os

ENTRY = """[Company] North Loop Pantry sells shelf-stable soup kits by subscription.
[Small job] Write a 3-line shelf card for tomato-lentil soup: taste, time, storage.
[Work handed in]
"Tomato Lentil Soup
Tasty and healthy.
Keep in a cool place."
[First score] 6/10. Shift lead: "Give exact minutes and what to add; 'tasty' tells shoppers nothing."
[Work after fix]
"Tomato Lentil Soup — earthy lentils, bright tomato
Ready in 18 minutes; add 3 cups water.
Store dry; use within 6 months after opening."
[Last score] 9/10. Shift lead: "That card goes on the shelf — you're hired for the next one."
"""


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
