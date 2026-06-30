import os
from termcolor import colored, cprint

class Stack:
    def __init__(self):
        self.items = []

    
    def push(self, item):
        self.items.append(item)
        cprint(f"{item} has been pushed into the stack.", "green")

   
    def pop(self):
        if self.is_empty():
            cprint("Stack Underflow! Stack is empty.", "red")
        else:
            item = self.items.pop()
            cprint(f"{item} has been popped from the stack.", "yellow")

    def peek(self):
        if self.is_empty():
            cprint("Stack is empty.", "red")
        else:
            cprint(f"Top element: {self.items[-1]}", "cyan")

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

    def display(self):
        if self.is_empty():
            cprint("Stack is empty.", "red")
        else:
            cprint("Stack (Top -> Bottom):", "blue")
            for item in reversed(self.items):
                print(item)

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def main():
    stack = Stack()

    while True:
        print("\n===== STACK MENU =====")
        print("1. Push")
        print("2. Pop")
        print("3. Peek")
        print("4. Display Stack")
        print("5. Check if Empty")
        print("6. Stack Size")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            value = input("Enter value to push: ")
            stack.push(value)

        elif choice == "2":
            stack.pop()

        elif choice == "3":
            stack.peek()

        elif choice == "4":
            stack.display()

        elif choice == "5":
            if stack.is_empty():
                cprint("Stack is Empty.", "red")
            else:
                cprint("Stack is NOT Empty.", "green")

        elif choice == "6":
            cprint(f"Stack Size: {stack.size()}", "magenta")

        elif choice == "7":
            cprint("Thank you! Exiting program...", "cyan")
            break

        else:
            cprint("Invalid choice! Please enter 1-7.", "red")

if __name__ == "__main__":
    main()


