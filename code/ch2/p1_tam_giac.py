chieu_cao = 5

for hang in range(1, chieu_cao + 1):
    for cot in range(hang):
        print("*", end=" ")
    print()

print()
for hang in range(1, chieu_cao + 1):
    print(" " * (chieu_cao - hang) + "*" * (2 * hang - 1))
