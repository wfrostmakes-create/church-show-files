import time
import sys
sys.path.append(r"C:\dmx-pi\python_client")
import dmx_control

def white_up():
    dmx_control.set_channels({4: 255, 8: 255})
def black_out():
    dmx_control.set_channels({1: 0, 2: 0, 3: 0, 4: 0, 5: 0, 6: 0,7: 0, 8: 0, 9: 0, 10: 0, 11: 0, 12: 0, 13: 0, 14: 0, 15: 0, 16: 0})
    
while True:
    user_input = input("Enter 'w' to turn on white, 'b' to turn off all lights, or 'q' to quit: ")
    if user_input.lower() == 'w':
        white_up()
    elif user_input.lower() == 'b':
        black_out()
    elif user_input.lower() == 'q':
        break
    else:
        print("Invalid input. Please try again.")

# while input("Press Enter to set channels 4 and 8 to 255...") == "":
#     print("Setting channels 4 and 8 to 255...")
#     dmx_control.set_channels({4: 255, 8: 255})
#     break


# while input("Press Enter to fade channels 4 and 8 to 0 over 1 second...") == "":
    
#     print("Fading channels 4 and 8 to 0 over 1 second...")
#     dmx_control.fade_channels({4: 0, 8: 0}, duration=1)
#     break

    