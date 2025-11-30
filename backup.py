import sys
import os
import shutil
import datetime
total_arg=len(sys.argv)
if total_arg != 3:
    print(total_arg)
    print("invalid argument")
    exit()

src=str(sys.argv[1])
print(src)
dest=str(sys.argv[2])
print(dest)

#src="G:\HeroVired\source"
#dest="G:\HeroVired\dest"
if os.path.exists(src):
    if os.path.exists(dest):
        files_src=os.listdir(src)
        files_dest=os.listdir(dest)
        for file in files_src:
            src_file_path=os.path.join(src,file)
            dest_file_path=os.path.join(dest, file)
            if not os.path.exists(dest_file_path):
                shutil.copy(src_file_path,dest_file_path)
            else:
                now = datetime.datetime.now()
                formatted_datetime = now.strftime("%Y%m%d%H%M%S")
                new_name=str(dest_file_path)+str(formatted_datetime)
                shutil.copy(src_file_path,new_name)
    else:
        print("Destination path is invalid")
        exit()
else:
    print("Source path is invalid")
    exit()
                
            
