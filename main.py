"""Copy the entry text to the grader output path.

Reads entry.txt next to this file, strips surrounding whitespace,
and writes it to /output/entry.txt deterministically.
"""
import os


def read_entry_text():
    folder = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(folder, 'entry.txt')
    with open(source, encoding='utf-8') as handle:
        return handle.read().strip()


def write_output_text(text):
    os.makedirs('/output', exist_ok=True)
    target = '/output/entry.txt'
    with open(target, 'w', encoding='utf-8') as handle:
        handle.write(text)


def main():
    write_output_text(read_entry_text())


if __name__ == '__main__':
    main()
