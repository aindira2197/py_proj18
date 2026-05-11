results = [56, 78, 91, 45, 88, 67, 99, 72]

passed = []
failed = []

for result in results:
    if result >= 70:
        passed.append(result)
    else:
        failed.append(result)

print("O'tganlar:")

for item in passed:
    print(item)

print("Yiqilganlar:")

for item in failed:
    print(item)

print("O'tganlar soni:", len(passed))
print("Yiqilganlar soni:", len(failed))
