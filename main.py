import scanner
from detector import run_detectors


def main():
    scanner.scan()
    for package in scanner.unsafe_packages:
        legit_name = scanner.finder(package)
        detections = run_detectors(
            package,
            legit_name,
            scanner.arr
        )
        print(f"\nSuspicious package: {package}")
        print(f"Closest legitimate package: {legit_name}")
        print(f"Detection rules: {detections}")
if __name__ == "__main__":
    main()