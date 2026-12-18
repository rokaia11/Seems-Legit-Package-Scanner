import re
import Levenshtein

RULES = []

homoglyphs = {
    'a': ['а', 'α'],
    'c': ['с'],
    'e': ['е', 'ε'],
    'i': ['і', 'ι'],
    'j': ['ј'],
    'o': ['о', 'ο'],
    'p': ['р', 'ρ'],
    's': ['ѕ'],
    'v': ['ν'],
    'x': ['х', 'χ'],
    'y': ['у', 'υ'],
    'A': ['А', 'Α'],
    'B': ['В', 'Β'],
    'C': ['С'],
    'E': ['Е', 'Ε'],
    'H': ['Н', 'Η'],
    'I': ['І', 'Ι'],
    'J': ['Ј'],
    'K': ['К', 'Κ'],
    'M': ['М', 'Μ'],
    'N': ['Ν'],
    'O': ['О', 'Ο'],
    'P': ['Р', 'Ρ'],
    'T': ['Т', 'Τ'],
    'X': ['Х', 'Χ'],
    'Y': ['Ү', 'Υ'],
    'Z': ['Ζ']
}

def detector(name):
    def decorator(function):
        RULES.append((name, function))
        return function
    return decorator

@detector("substitution")
def check_sub(package_name, legit_name):
    if len(package_name) != len(legit_name):
        return None
    differences = 0
    for first, second in zip(package_name, legit_name):
        if first != second:
            differences += 1    
    if differences > 0:
        return "substitution"
    return None

@detector("insertion")
def check_insert(package_name, legit_name):
    if len(package_name) != len(legit_name) + 1:
        return None
    for i in range(len(package_name)):
        suspicious = package_name[:i] + package_name[i+1:]
        if suspicious == legit_name:
            return "insertion"
    return None

@detector("deletion")
def check_delete(package_name, legit_name):
    if len(legit_name) != len(package_name) + 1:
        return None
    for i in range(len(package_name) + 1):
        suspicious = fr"^{package_name[:i]}.{package_name[i:]}$"
        if re.match(suspicious, legit_name):
            return "deletion"
    return None

@detector("homoglyph")
def check_homoglyph(package_name, legitimate_name):
    if len(package_name) != len(legitimate_name):
        return None
    for suspicious, legitimate in zip(package_name, legitimate_name):
        if suspicious != legitimate:
            if legitimate in homoglyphs and suspicious in homoglyphs[legitimate]:
                return "homoglyph"
    return None

@detector("combosquatting")
def check_combo(package_name, legitimate_packages):
    try:
        parts = re.split(r'[-_.]', package_name)
        if len(parts) > 1:
            for part in parts:
                if part in legitimate_packages:
                    return "combosquatting"
    except Exception:
        return None
    return None

def run_detectors(package_name, legit_name, legitimate_packages): 
    detections = [] 
    for rule_name, rule in RULES: 
        if rule_name in ["combosquatting"]: 
            result = rule(package_name, legitimate_packages) 
        else: 
            result = rule(package_name, legit_name) 
        if result: 
            detections.append(result) 
    return detections