import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("I didn't drop your call — I just gave it a dramatic cliffhanger so you'd finally appreciate me.")
