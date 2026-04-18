import os
import time

while True:
    if os.path.exists("data/new_data.csv"):
        print("New data found → retraining model...")
        os.system("python retrain.py")
        os.remove("data/new_data.csv")
        print("Done retraining")

    time.sleep(3600)