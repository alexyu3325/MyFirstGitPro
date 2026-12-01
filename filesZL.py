import shutil
import logging
from pathlib import Path
from datetime import datetime

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

orginal_dir=Path(r"批量文件整理HandsOn\文件源")  # Replace with your target directory path
target_dir=Path(r"批量文件整理HandsOn\整理后")  # Replace with your target directory path

for file in orginal_dir.rglob("*"):
    if file.is_file():
        fn=file.name    #完整文件名 aaa.txt
        fsSuffix=file.suffix    #带电脑的后缀 .txt
        timestamp=file.stat().st_mtime    #获取文件修改时间
        timeformat =datetime.fromtimestamp(timestamp).strftime("%Y%m%d%H%M%S")    #格式化时间
        newfn=f"{timeformat}_{fn}"    #新文件名 20230808123456_aaa.txt
        logging.info(f"Processing file: {file}, New filename: {newfn}")
        folder="其他日志"
        match fsSuffix:
            case ".txt":
                folder="文本日志"
            case ".jpg" | ".png":
                folder="图片日志"
            case ".word":
                folder="Word日志"
            case ".xlsx":
                folder="Excel日志"
            case ".zip":
                folder="压缩包日志"
        target_dir.joinpath(folder).mkdir(exist_ok=True)    #创建子目录
        # file.rename(target_dir.joinpath("文本日志", fn))  #移动文件
        shutil.copyfile(file, target_dir.joinpath(folder, newfn))  #复制文件

        logging.info(f"Copied file {file} to {target_dir.joinpath(folder, newfn)}")