import os
import time
from maze_engine import Maze

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    while True:
        clear_screen()
        print("=" * 40)
        print("LABYRINTH ARCHITECT")
        print("=" * 40)
        print("This code creates unique maze")
        print("then code can solve it itself")
        print("-" * 40)

        try:
            size = int(input("Input size of the maze: "))
            if size < 5: size = 5
            if size > 40:
                print("There is a limit of size. 40 is maximum")
                size = 40
        except ValueError:
            print("")
            size = 21

        print("\nGenerating maze structure...")
        time.sleep(1)

        labyrinth = Maze(size, size)
        labyrinth.generate()

        print(labyrinth.get_grid_string())
        print("\nLabyrinth is ready!")
        input("Click 'ENTER', to find solution.")

        print("\nSearching for path...")
        time.sleep(0.5)
        found = labyrinth.solve()

        clear_screen()
        print("=" * 40)
        print("Solution")
        print("=" * 40)
        print(labyrinth.get_grid_string())

        if found:
            print(f"\nDone! Path is marked by: '··'")
        else:
            print("\nError: no exit found (This shouldn't happen).")

        print("-" * 40)
        dec = input("Do you want to create another one? (y/n): ")
        if dec.lower() != 'y':
            print("See you next time!")
            break


if __name__ == "__main__":
    main()