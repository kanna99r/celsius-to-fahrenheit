import argparse


def main():
    parser = argparse.ArgumentParser(description='Celsius to fahrenheit')
    parser.add_argument("celsius", type=float)
    args = parser.parse_args()
    celsius = args.celsius
    try:
        result = celsius * 9 / 5 + 32
    except (ArithmeticError, ValueError) as error:
        parser.error(str(error))
    print(result)


if __name__ == "__main__":
    main()
