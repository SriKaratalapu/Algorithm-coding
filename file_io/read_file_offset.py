# Now write a script that, on startup, reads
#  checkpoint.txt if it exists (default to 0 if not), 
# seeks to that offset, reads only new lines, 
# prints them, and updates the checkpoint. 
# Run it twice against the same file with no 
# changes in between — second run should print nothing.

#Now append a few new lines to the file manually and
#run your script from again — it 
#should print only the new lines.

from pathlib import Path

def read_file_offset(checkpoint,filename):

    try : 
        offset = 0
        if Path(checkpoint).is_file():
            with open(checkpoint,'r') as checkpointfile:
                offset = int(checkpointfile.read().strip())

        with open(filename,'rb') as file:
            file.seek(offset)
            while True:
                line = file.readline()

                if not line:
                    break
                print(line.decode().rstrip("\n"))
            new_offset = file.tell()

        with open(checkpoint,'w') as f:
            f.write(str(new_offset))

    except FileNotFoundError:
        print(f"File not found : {filename}")

    except OSError as e:
        print(f"Error occured while reading the file: {e}")

file_path = Path(__file__).parent.parent / "README.md"
read_file_offset('checkpoint.txt',file_path)