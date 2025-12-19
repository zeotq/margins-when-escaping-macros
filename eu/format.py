import sys
import os
import re

# Alignment
def align_backslashes(lines):
    max_len = 0

    for line in lines:
        match = re.match(r'^(.*?)(\\)\s*$', line)
        if match:
            max_len = max(max_len, len(match.group(1)))

    formatted = []
    for line in lines:
        def repl(match):
            code_part = match.group(1)
            slash = match.group(2)
            return code_part.ljust(max_len) + slash

        formatted.append(
            re.sub(r'^(.*?)(\\)\s*$', repl, line)
        )

    return formatted


def reduce_spaces_before_backslash(lines):
    formatted = []
    for line in lines:
        formatted.append(
            re.sub(
                r'^(.*?)\s*(\\)\s*$',
                lambda m: m.group(1) + " " + m.group(2),
                line
            )
        )
    return formatted


def main():
    args = sys.argv[1:]

    reduce_spaces = "-r" in args

    try:
        file_index = args.index("-f")
    except ValueError:
        print(
            "Error: Specify files after the -f flag.\n"
            "Usage: python format.py [-r] -f <file1> <file2> ..."
        )
        sys.exit(1)

    if file_index == len(args) - 1:
        print("Error: No files specified after the -f flag.")
        sys.exit(1)

    file_paths = args[file_index + 1:]

    for file_path in file_paths:
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                code = f.read()

            lines = code.split("\n")

            formatted_lines = (
                reduce_spaces_before_backslash(lines)
                if reduce_spaces
                else align_backslashes(lines)
            )

            with open(file_path, "w", encoding="utf-8") as f:
                f.write("\n".join(formatted_lines))

            print(f"File processed: {file_path}")

        except Exception as e:
            print(f"Error processing {file_path}: {e}")


if __name__ == "__main__":
    main()
