import array

box1 = {"apple", "granola bar", "banana", "pretzels"}
box2 = {"banana", "pretzels", "juice box", "crackers"}

print("Box 1 snacks:", box1)
print("Box 2 snacks:", box2)


box1.add("orange")
print("\nAfter adding 'orange' to Box 1:", box1)

shared_snacks = box1.intersection(box2)
print("Snacks in both boxes:", shared_snacks)


snack_counts = array.array('i', [5, 8, 3, 10])
print("\nInitial snack counts:", snack_counts)


snack_counts.insert(0, 6)      # insert at the start
snack_counts.append(7)         # add at the end
print("After insert() and append():", snack_counts)

value_to_count = 7
occurrences = snack_counts.count(value_to_count)
print(f"\nNumber of times {value_to_count} appears:", occurrences)

snack_counts.reverse()
print("Reversed snack counts:", snack_counts)

print("\n--- School Snack Counter Summary ---")
print("Total unique snacks in Box 1:", len(box1))
print("Total unique snacks in Box 2:", len(box2))
print("Shared snacks:", shared_snacks)
print("Final snack count array:", snack_counts)