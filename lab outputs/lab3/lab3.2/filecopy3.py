import os

source = destination = None

try:
    # Open source file
    source = os.open("source.txt", os.O_RDONLY)

    # Open destination file
    destination = os.open("destination.txt",
                          os.O_WRONLY | os.O_CREAT | os.O_TRUNC,
                          0o644)

    # Read and write data
    while True:
        data = os.read(source, 1024)

        if not data:
            break

        while data:
            n = os.write(destination, data)
            data = data[n:]

    print("File data copied successfully")

except OSError as e:
    print("Error:", e)

finally:
    # Close both files
    for fd in (source, destination):
        if fd is not None:
            try:
                os.close(fd)
            except OSError as e:
                print("Error c")
