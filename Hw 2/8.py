clubA = {"Amit", "Riya", "John"}
clubB = {"Riya", "Sara", "John"}

print("Both clubs:", clubA & clubB)
print("Only Club A:", clubA - clubB)
print("Either club:", clubA | clubB)

print("Both count:", len(clubA & clubB))
print("Only A count:", len(clubA - clubB))
print("Either count:", len(clubA | clubB))
