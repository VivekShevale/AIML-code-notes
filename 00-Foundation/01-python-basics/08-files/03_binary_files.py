"""
Topic: Binary Files
-------------------
Binary files (images, audio, PDF, .exe) hold raw BYTES, not text.
- Open with 'rb', 'wb', 'ab', 'rb+'.
- read() returns bytes (b'...'), write() needs bytes, not str.
- No encoding parameter: bytes are read and written exactly as they are.

str  -> bytes : "text".encode("utf-8")
bytes -> str  : b"text".decode("utf-8")
"""

from pathlib import Path

BASE = Path(__file__).parent
OUT = BASE / "data" / "output"
OUT.mkdir(parents=True, exist_ok=True)
bin_file = OUT / "data.bin"

# 1. Writing bytes
with open(bin_file, "wb") as f:
    f.write(b"Hello")                       # bytes literal
    f.write(" Python".encode("utf-8"))      # str converted to bytes
    f.write(bytes([33, 10]))                # 33 = '!', 10 = newline

# 2. Reading bytes
with open(bin_file, "rb") as f:
    data = f.read()
print(data)                                 # b'Hello Python!\n'
print(type(data))                           # <class 'bytes'>
print(data[0])                              # 72 (indexing bytes gives an int)
print(data.decode("utf-8"), end="")         # Hello Python!

# 3. Writing str to a binary file is an error
try:
    with open(bin_file, "ab") as f:
        f.write("text")
except TypeError as e:
    print("TypeError:", e)                  # a bytes-like object is required, not 'str'

# 4. Reading in chunks and seeking
with open(bin_file, "rb") as f:
    print(f.read(5))                        # b'Hello'
    f.seek(6)
    print(f.read(6))                        # b'Python'

# 5. Copying any file (image, PDF...) chunk by chunk
src = BASE / "data" / "sample.csv"
dst = OUT / "sample_copy.csv"
with open(src, "rb") as fin, open(dst, "wb") as fout:
    while chunk := fin.read(1024):          # read 1 KB at a time
        fout.write(chunk)
print("Copied bytes:", dst.stat().st_size == src.stat().st_size)   # Copied bytes: True

# 6. bytearray: mutable bytes, useful for editing binary data
ba = bytearray(data)
ba[0:5] = b"HELLO"
print(bytes(ba))                            # b'HELLO Python!\n'
