import os

LINE = "★★★★☆ — Warm lap, great snacks, but the human hogs the bed and fires up the vacuum monster daily. Still, the belly rubs keep me coming back."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
