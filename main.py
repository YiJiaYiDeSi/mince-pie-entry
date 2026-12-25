import os
TEXT = "I was defragging the kitchen when the pie fell into my charging port; technically, it installed itself."
def main():
    assert len(TEXT) <= 160
    os.makedirs("/output", exist_ok=True)
    open("/output/entry.txt", "w").write(TEXT + "\n")
    print(TEXT)
if __name__ == "__main__":
    main()
