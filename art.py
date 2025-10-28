from colors import Colors

# Using a 2d array, try to recreate something like this in the terminal:
# https://www.clipartmax.com/png/middle/133-1334472_mario-clipart-8bit-super-mario-8-bit.png

# Note: You get ONE print statement


def demo():
    print("Hello")
    print(f"{Colors.BRIGHT_RED}This is red text{Colors.RESET}")
    print(f"{Colors.BLUE}{chr(0x2588)*2}{Colors.RESET}")
    # Colors.RESET sets the output color back to the console default


if __name__ == "__main__":
    demo()
