import csv
import Levenshtein

unsafe_packages = []
arr = []
count = 0

def user_package_file():
    try:
        with open("requirement.txt",encoding="utf-8") as file:
            with open("requirement.csv", "w", newline="",encoding="utf-8") as csvfile:
                writer = csv.DictWriter(
                    csvfile,
                    fieldnames=["name", "version"]
                )
                writer.writeheader()
                for line in file:
                    line = line.strip()
                    if line == "":
                        continue
                    if "==" in line:
                        name, version = line.split("==")
                        name = name.strip()
                        version = version.strip()
                    else:
                        name = line.strip()
                        version = ""
                    writer.writerow({
                        "name": name,
                        "version": version
                    })
    except FileNotFoundError:
        print("requirement.txt not found")

def load_packages():
    global arr
    global count
    with open("packages.csv", "r", newline="",encoding="utf-8") as file:
        reader = csv.reader(file)
        for row in reader:
            arr.append(row[1].strip())
    arr.sort()
    count = len(arr)

def binary_search(target):
    l = 0
    r = count - 1
    is_it_there = False

    while l <= r:
        middle = l + (r - l) // 2
        if arr[middle] == target:
            is_it_there = True
            break
        if arr[middle] < target:
            l = middle + 1
        else:
            r = middle - 1
    if is_it_there == False:
        unsafe_packages.append(target)
    return unsafe_packages

def finder(package_name):
    if not arr:
        return None
    best_index = 0
    min_dist = Levenshtein.distance(package_name, arr[0])
    for j in range(1, len(arr)):
        current = Levenshtein.distance(package_name, arr[j])
        if current < min_dist:
            min_dist = current
            best_index = j
    return arr[best_index]

def scan():
    user_package_file()
    load_packages()
    with open("requirement.csv",encoding='utf-8') as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            clean_name = row[0].strip()
            binary_search(clean_name)
    return unsafe_packages

if __name__ == '__main__':
    scan()