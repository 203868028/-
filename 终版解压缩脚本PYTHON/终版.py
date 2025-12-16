import os
import zipfile
import tarfile
from pathlib import Path

# 尝试导入rarfile库，用于支持rar格式
rarfile_available = False
try:
    import rarfile
    rarfile_available = True
    # 自动检测WinRAR安装路径
    import sys
    winrar_paths = [
        r"C:\Program Files\WinRAR\UnRAR.exe",
        r"C:\Program Files (x86)\WinRAR\UnRAR.exe"
    ]
    
    winrar_found = False
    for path in winrar_paths:
        if Path(path).exists():
            rarfile.UNRAR_TOOL = path
            winrar_found = True
            break
    
    # 如果未找到，使用默认配置
    if not winrar_found:
        # 可以手动设置路径
        # rarfile.UNRAR_TOOL = r"C:\Program Files\WinRAR\UnRAR.exe"
        pass
except ImportError:
    pass

def extract_zip(file_path, extract_dir):
    """解压zip文件"""
    with zipfile.ZipFile(file_path, 'r') as zip_ref:
        zip_ref.extractall(extract_dir)

def extract_tar(file_path, extract_dir):
    """解压tar文件（包括tar.gz、tar.bz2等）"""
    with tarfile.open(file_path, 'r') as tar_ref:
        tar_ref.extractall(extract_dir)

def extract_rar(file_path, extract_dir):
    """解压rar文件"""
    with rarfile.RarFile(file_path, 'r') as rar_ref:
        rar_ref.extractall(extract_dir)

def extract_all_archives():
    # 获取当前脚本所在目录
    current_dir = Path(__file__).parent
    print(f"正在处理目录: {current_dir}")
    
    # 遍历目录内所有文件
    for file_path in current_dir.iterdir():
        if file_path.is_file():
            file_name = file_path.name
            lower_name = file_name.lower()
            
            try:
                # 检查文件类型并选择相应的解压方法
                if lower_name.endswith('.zip'):
                    # 创建解压目录
                    extract_dir = current_dir / file_path.stem
                    if not extract_dir.exists():
                        extract_dir.mkdir()
                    
                    print(f"正在解压: {file_name}")
                    extract_zip(file_path, extract_dir)
                    print(f"解压完成: {file_name} -> {extract_dir.name}")
                
                elif lower_name.endswith('.rar'):
                    if rarfile_available:
                        try:
                            # 创建解压目录
                            extract_dir = current_dir / file_path.stem
                            if not extract_dir.exists():
                                extract_dir.mkdir()
                            
                            print(f"正在解压: {file_name}")
                            extract_rar(file_path, extract_dir)
                            print(f"解压完成: {file_name} -> {extract_dir.name}")
                        except Exception as e:
                            if "Cannot find working tool" in str(e):
                                print(f"解压失败: {file_name}")
                                print(f"原因: 找不到unrar命令行工具")
                                print(f"解决方案:")
                                print(f"1. 安装WinRAR或7-Zip")
                                print(f"2. 将工具添加到系统环境变量")
                                print(f"3. 或在程序中手动设置路径:")
                                print(f"   rarfile.UNRAR_TOOL = r\"C:\\Program Files\\WinRAR\\UnRAR.exe\"")
                            else:
                                print(f"解压失败: {file_name}, 错误: {str(e)}")
                    else:
                        print(f"注意: {file_name} 是rar格式，需要安装rarfile库和unrar工具支持")
                        print(f"安装方法: python -m pip install rarfile")
                        print(f"并确保系统已安装unrar工具(WinRAR或7-Zip)")
                
                elif lower_name.endswith(('.tar', '.tar.gz', '.tar.bz2', '.tgz', '.tbz2')):
                    # 创建解压目录
                    extract_dir = current_dir / (file_path.stem if not file_path.stem.endswith('.tar') else file_path.stem[:-4])
                    if not extract_dir.exists():
                        extract_dir.mkdir()
                    
                    print(f"正在解压: {file_name}")
                    extract_tar(file_path, extract_dir)
                    print(f"解压完成: {file_name} -> {extract_dir.name}")
                
                # 对于7z格式，提示需要安装额外工具
                elif lower_name.endswith('.7z'):
                    print(f"注意: {file_name} 是7z格式，需要安装额外工具支持")
                    print(f"可以使用py7zr库: python -m pip install py7zr")
                    
            except Exception as e:
                print(f"解压失败: {file_name}, 错误: {str(e)}")
        elif file_path.is_dir():
            # 跳过子目录
            continue

if __name__ == "__main__":
    print("开始解压所有压缩包...")
    extract_all_archives()
    print("所有操作完成！")

