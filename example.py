# A simple robot following a survillance for a case.
import time
diamond_visible = True
robot_state = "stable"
count = 0
for i in range(0,1):
    while diamond_visible:
        if robot_state == "stable":
            print("OK")
            count = count + 1
            time.sleep(1)
            if count == 9:
                diamond_visible = False
                print("Count Failed at ", count)
        else:
            print("Problem Detected")

