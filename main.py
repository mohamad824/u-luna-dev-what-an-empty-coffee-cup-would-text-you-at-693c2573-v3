import os

MESSAGE = "It's 3 PM. I've been empty since noon. The kettle and I are forming a union. The tea bag winked at me. Refill me or I'm defecting to the water cooler."

assert len(MESSAGE) <= 160, len(MESSAGE)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(MESSAGE)
    # no trailing newline
if __name__ == "__main__":
    print(len(MESSAGE))
