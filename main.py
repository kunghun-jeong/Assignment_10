import json
from typing import List

def path_to_file_list(path: str) -> List[str]:
    """Reads a file and returns a list of lines in the file"""
    with open(path, "r", encoding="utf-8") as f:
        # 개행 제거, 뒤쪽 공백 제거
        return [line.rstrip("\n") for line in f]

def train_file_list_to_json(en_lines: List[str], de_lines: List[str]) -> List[str]:
    """Pair English/German lines and return JSON-lines as strings"""
    out: List[str] = []
    for en, de in zip(en_lines, de_lines):  # 영어, 독일어 순서 유지
        if not en or not de:
            continue
        obj = {"English": en, "German": de}
        out.append(json.dumps(obj, ensure_ascii=False))
    return out

def write_file_list(path: str, lines: List[str]) -> None:
    """Write each JSON string as one line"""
    with open(path, "w", encoding="utf-8") as f:
        for line in lines:
            f.write(line + "\n")

if __name__ == "__main__":
    en = path_to_file_list("english.txt")
    de = path_to_file_list("german.txt")
    records = train_file_list_to_json(en, de)
    write_file_list("concated.json", records)
