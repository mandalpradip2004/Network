#Stop &  Wait

import random
import time

total_frames = int(input("Enter number of frames: "))
timeout_limit = 3

for frame in range(1, total_frames + 1):
    while True:
        print(f"\nSender: Sending frame {frame}")

        send_time = random.randint(1, 3)
        time.sleep(send_time)

        frame_status = random.choice(["received", "lost", "corrupted"])

        if frame_status == "received":
            print(f"Receiver: Frame {frame} received correctly")

            ack_time = random.randint(1, 3)
            time.sleep(ack_time)

            if ack_time < timeout_limit:
                print(f"Receiver: ACK {frame} sent")
                print(f"Sender: ACK {frame} received")
                break
            else:
                print("ACK delayed...")
                print("Sender: Timeout occurred")
                print(f"Sender: Resending frame {frame}")

        elif frame_status == "lost":
            print(f"Frame {frame} lost during transmission.")
            print("Sender: Timeout occurred")
            print(f"Sender: Resending frame {frame}")

        else:
            print(f"Frame {frame} corrupted")
            print("Receiver: Frame discarded")
            print("Sender: Timeout occurred")
            print(f"Sender: Resending frame {frame}")

print("\nAll frames transmitted successfully.")