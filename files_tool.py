from pathlib import Path

BASE = Path("D:/ws/mcp_data").resolve()


def safe_path(path):
    full_path = (BASE / path).resolve()
    if full_path.is_relative_to(BASE):
        return full_path
    raise PermissionError()


if __name__ == "__main__":
    tests = ["notes.txt", "..\\..\\secret.txt", "C:\\Users\\you\\.ssh\\id_ed25519"]
    for path in tests:
        try:
            print("OK     ", safe_path(path))
        except PermissionError:
            print("BLOCKED", path)