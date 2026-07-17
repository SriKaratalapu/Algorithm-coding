# Parse /etc/passwd-style lines (name:uid:path) 
# into (name, uid, path) tuples.
# From the parsed data, build a dict of uid 
# -> list of names sharing that uid.
# From, print only the UIDs that have more than 
# one name, with their counts.

from pathlib import Path


def parse_etc_passwd(passwd_file):
    try :
        lst = []
        with open(passwd_file,'r') as file:
            for content in file:
                line = content.strip()
                if line:
                    fields = line.split(':')
                    if len(fields) >= 7:
                        (name,uid,path) = fields[0],fields[2],fields[5]
                        lst.append((name,uid,path))
                    else:
                        pass
        return lst
    
    except FileNotFoundError:
        print(f"File not found {passwd_file}")
    
    except OSError as e:
        print(f"Error reading the file {e}")

def uid_dict(lst):
    dct = {}
    for (name,uid,path) in lst:
        if uid not in dct:
            dct[uid] = [name]
        else:
            dct[uid].append(name)
    return dct

def print_uids(dct,n):
    for uid,lst_names in dct.items():
        length = len(lst_names)
        if length > n:
            print(uid)
    

file_path = Path('/etc/passwd')
lst = parse_etc_passwd(file_path)
print_uids(uid_dict(lst),1)