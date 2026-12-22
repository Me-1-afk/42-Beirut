class Plant:

    def __init__(self, Name: str, Height: int, Age: int) -> None:
        self.Name = Name
        self.Height = Height
        self.Age = Age

    def show(self) -> None:
        print(f"{self.Name}: {self.Height}cm, {self.Age} days old")

def main():
    rose = Plant("Rose", 25, 30)
    sun = Plant("Sunflower", 80, 45)
    cactus = Plant("Cactus", 15, 120)
    
    print("=== Garden Plant Registery ===")
    rose.show()
    sun.show()
    cactus.show()

if __name__ == "__main__":
    main()