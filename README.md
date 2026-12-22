# Python File Handling Examples

This repository contains beginner-friendly Python examples demonstrating common file-handling operations.

## Examples

1. Open and read a file
2. Open and write to a file
3. Append text to an existing file
4. Create a file using append mode
5. Create a new file using exclusive creation mode
6. Read a file using `with open(...)`
7. Read a file automatically without calling `close()`
8. Read a single line using `readline()`
9. Read two lines using `readline()`
10. Read every line using a loop
11. Delete a file using `os.remove()`

## File Modes

| Mode | Meaning |
|---|---|
| `"r"` | Read an existing file |
| `"w"` | Write to a file; creates it if it does not exist and replaces existing content |
| `"a"` | Append to a file; creates it if it does not exist |
| `"x"` | Create a new file; raises an error if the file already exists |

## Basic Example

```python
f = open("file1.txt", "r")
print(f.read())
f.close()
