from evdev import UInput, ecodes as e
import evdev

def run():
    device = evdev.InputDevice("/dev/input/event6")
    print(device)

    for event in device.read_loop():
        if event.type == evdev.ecodes.EV_KEY:
            print(evdev.categorize(event))

print(e.KEY_TAB)
# run()