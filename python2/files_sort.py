import os
import sys


def sort_files(directory):
    """Файлы папки (без подпапок): сначала по расширению, потом по имени."""
    files = [f for f in os.listdir(directory)
             if os.path.isfile(os.path.join(directory, f))]
    return sorted(files, key=lambda f: (os.path.splitext(f)[1], f))


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "."
    for name in sort_files(path):
        print(name)

# 7
