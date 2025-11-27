import sys

# Check if two arguments are passed
if len(sys.argv) != 3:
    print("Usage: python3 attendance_tracker.py <classes_held> <classes_attended>")
    sys.exit(1)

classes_held = int(sys.argv[1])
classes_attended = int(sys.argv[2])

if classes_held == 0:
    print("Classes held cannot be zero.")
    sys.exit(1)

attendance_percentage = (classes_attended / classes_held) * 100

print("Classes Held:", classes_held)
print("Classes Attended:", classes_attended)
print("Attendance Percentage:", attendance_percentage)
