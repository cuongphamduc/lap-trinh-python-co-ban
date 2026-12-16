import keyword

print("Số từ khoá:", len(keyword.kwlist))
for i in range(0, len(keyword.kwlist), 7):
    print("  ".join(f"{tu:<8}" for tu in keyword.kwlist[i:i + 7]).rstrip())
print("Từ khoá mềm:", ", ".join(keyword.softkwlist))
