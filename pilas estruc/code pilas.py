class Stack:

    def __init__(self):
        self.__items = []

    def is_empty(self):
        return len(self.__items) == 0

    def push(self, item):
        self.__items.append(item)
        print(f"[PUSH] '{item}' added to the stack.")

    def pop(self):
        if not self.is_empty():
            removed = self.__items.pop()
            print(f"[POP] '{removed}' removed from the stack.")
            return removed
        print("[POP] Stack is empty, nothing to remove.")
        return None

    def top(self):
        if not self.is_empty():
            print(f"[TOP] Top element: '{self.__items[-1]}'")
            return self.__items[-1]
        print("[TOP] Stack is empty.")
        return None

    def size(self):
        total = len(self.__items)
        print(f"[SIZE] Stack has {total} element(s).")
        return total

    def print_stack(self):
        if not self.is_empty():
            print(f"[STACK] Elements (bottom to top): {self.__items}")
        else:
            print("[STACK] Stack is empty.")


class TextEditor:

    def __init__(self):
        self.__current_text = ""
        self.__undo_stack = Stack()
        self.__redo_stack = Stack()

    def get_text(self):
        return self.__current_text

    def write(self, new_text):
        self.__undo_stack.push(self.__current_text)
        self.__redo_stack = Stack()
        self.__current_text += new_text
        print(f"[WRITE]  Current text: '{self.__current_text}'")

    def delete(self, num_chars):
        if len(self.__current_text) == 0:
            print("[DELETE] Nothing to delete.")
            return
        self.__undo_stack.push(self.__current_text)
        self.__redo_stack = Stack()
        self.__current_text = self.__current_text[:-num_chars]
        print(f"[DELETE] Current text: '{self.__current_text}'")

    def undo(self):
        if self.__undo_stack.is_empty():
            print("[UNDO]   No actions to undo.")
            return
        self.__redo_stack.push(self.__current_text)
        self.__current_text = self.__undo_stack.pop()
        print(f"[UNDO]   Current text: '{self.__current_text}'")

    def redo(self):
        if self.__redo_stack.is_empty():
            print("[REDO]   No actions to redo.")
            return
        self.__undo_stack.push(self.__current_text)
        self.__current_text = self.__redo_stack.pop()
        print(f"[REDO]   Current text: '{self.__current_text}'")

    def show_status(self):
        print("\n" + "=" * 50)
        print(f"  Current text  : '{self.__current_text}'")
        print(f"  Undo history  : {self.__undo_stack.size()} state(s)")
        print(f"  Redo history  : {self.__redo_stack.size()} state(s)")
        print("=" * 50 + "\n")


if __name__ == "__main__":

    editor = TextEditor()

    print("\n--- Writing text ---")
    editor.write("Hello ")
    editor.write("world")
    editor.write("!")
    editor.show_status()

    print("--- Undoing last 2 actions ---")
    editor.undo()
    editor.undo()
    editor.show_status()

    print("--- Redoing 1 action ---")
    editor.redo()
    editor.show_status()

    print("--- Deleting 3 characters ---")
    editor.delete(3)
    editor.show_status()

    print("--- Undoing the deletion ---")
    editor.undo()
    editor.show_status()

    print("--- Trying to redo after a new write ---")
    editor.write(" How are you?")
    editor.redo()
    editor.show_status()