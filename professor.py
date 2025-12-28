import random

def main():
    score = 0
    level = get_level()
    for i in range(10):
        count = 0
        x = generate_integer(level)
        y = generate_integer(level)
        while True:
            if count == 3:
                print(f"{x} + {y} = {x + y}")
                break
            try:
                result = int(input(f"{x} + {y} = "))
                if result == (x + y):
                    score += 1
                    break
                else:
                    count += 1
                    print("EEE")
                    pass
            except ValueError:
                print("EEE")
                count += 1
                pass
    print("Score:", score)

def get_level():
    while True:
        try:
            level = int(input("Level: "))
            if level not in [1, 2, 3]:
                pass
            else:
                return level
        except ValueError:
            pass

def generate_integer(level):
    if level == 1:
        return random.randrange(0, 10)
    elif level == 2:
        return random.randrange(10, 100)
    elif level == 3:
        return random.randrange(100, 1000)
    else:
        raise ValueError

if __name__ == "__main__":
    main()
