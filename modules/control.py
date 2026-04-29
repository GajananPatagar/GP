import pyautogui
import time

class ControlSystem:

    def click(self, x, y):
        pyautogui.moveTo(x, y)
        time.sleep(0.2)
        pyautogui.click()
        return f"Clicked at {x},{y}"

    def type(self, text):
        pyautogui.write(text, interval=0.05)
        return f"Typed: {text}"

    def hotkey(self, *keys):
        pyautogui.hotkey(*keys)
        return f"Hotkey: {'+'.join(keys)}"
