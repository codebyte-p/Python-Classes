# # # A robot is programmed to move forward 10 steps. However, the robot has an emergency stop system.
# # #  Ask the user to enter the step at which the emergency stop is activated. Once activated,
# # #  the robot must immediately stop moving.


# import time
# emg = []
# for i in range(1, 3):
#     emg.append(int(input("Enter emergency stop steps: ")))
# for step in range(1, 11):
#     print("Robot moved", step, "steps")
#     time.sleep(1)

#     if step == emg[0] or step == emg[1]:
#         print("Emergency stop activated!")
#         break
# print("Robot stopped.")