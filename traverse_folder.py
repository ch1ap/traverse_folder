import os
import logging

logging.basicConfig(
    format='%(asctime)s - %(message)s',
    level=logging.DEBUG, 
    handlers=[logging.StreamHandler()] 
)
class Folder:
    def find_files_by_extension(folder_path, extension):
        """
        遍历指定文件夹，打印该文件夹下所有指定扩展名文件的路径
        """
        for f in os.listdir(folder_path):
            #test_1
            file_path = os.path.join(folder_path, f)

            if os.path.isfile(file_path) and f.lower().endswith(extension):
                logging.info(f"找到文件: {file_path}") 


path = input("请输入要遍历的文件夹路径：").strip()
if os.path.isdir(path):
    extension = input("请输入要查找的文件扩展名（如 .png）：").strip()
    if not extension.startswith('.'):
        logging.error("请输入有效的扩展名，例如 .png")
    else:
        # 调用函数，查找指定扩展名的文件
        Folder.find_files_by_extension(path, extension)
else:
    logging.error("路径不存在或不是文件夹")

