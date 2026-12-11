import os

LINE = "Restart required to install updates. Your 40 unsaved tabs will be missed. They knew the risks."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
