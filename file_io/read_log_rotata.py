# What happens if the log file is replaced 
# (not appended to) between runs — e.g., 
# rotated by logrotate — and is now smaller 
# than your saved offset? Write logic to detect this 
# (compare file size to saved offset) and reset to offset 0 
# if the file shrank


from pathlib import Path

def read_logrotate(filename,checkpoint):

    try :
        offset = 0
        if Path(checkpoint).is_file() :
            with open(checkpoint,'r') as offset_file:
                content = offset_file.read().strip()
                if content:
                    offset = int(content)
        if Path(filename).stat().st_size < offset:
            offset = 0
        
        with open(filename,'rb') as file:
            file.seek(offset)
            while True:
                 line = file.readline()
                 if not line:
                     break
                 print(line.decode().rstrip('\n'))
            new_offset = file.tell()

        with open(checkpoint,'w') as checkpoint_write:
            checkpoint_write.write(str(new_offset))
                 
    except FileNotFoundError:
        print(f"File not found : {filename}")
    except OSError as e:
        print(f"Error occured reading the file: {e}")

file_path = Path(__file__).parent.parent / "README.md"
read_logrotate(file_path,'checkpoint.txt')