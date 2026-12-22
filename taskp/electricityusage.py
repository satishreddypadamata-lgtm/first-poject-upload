print("----- ELECTRICITY USAGE ANALYZER -----")
usage = []
for i in range(1, 8):
    units = float(input("Enter Day " + str(i) + " electricity usage: "))
    usage.append(units)
total = sum(usage)
average = total / 7
maximum = max(usage)
print("\n----- ELECTRICITY REPORT -----")
print("Total Usage:", total, "Units")
print("Average Usage:", round(average, 2), "Units")
print("Maximum Usage:", maximum, "Units")
