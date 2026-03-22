import os
from pathlib import Path
from typing import Set, Tuple

def find_files_in_directory(folder_path: str) -> Set[str]:
    '''
    读取文件夹及其子目录的文件，返回相对于根目录的路径
    '''
    all_files = set()
    root_path = Path(folder_path)
    
    for root, dirs, files in os.walk(folder_path):
        for file in files:
            file_path = os.path.join(root, file)
            # 转换为相对于根目录的路径
            rel_path = Path(file_path).relative_to(root_path)
            all_files.add(str(rel_path))
    return all_files

def extract_filenames(file_paths: Set[str]) -> Set[str]:
    """
    从相对路径集合中提取纯文件名（包括扩展名）
    """
    filenames = set()
    for path in file_paths:
        filename = Path(path).name
        filenames.add(filename)
    return filenames

def compare_folders(folder_a: str, folder_b: str, only_file_name: bool = True) -> dict:
    """
    比较两个文件夹的文件名集合关系
    """
    print(f"正在扫描文件夹: {folder_a} ...")
    files_a_with_path = find_files_in_directory(folder_a)
    
    print(f"正在扫描文件夹: {folder_b} ...")
    files_b_with_path = find_files_in_directory(folder_b)
    
    # 根据比较方式决定使用的集合
    if only_file_name:
        files_a = extract_filenames(files_a_with_path)
        files_b = extract_filenames(files_b_with_path)
    else:
        files_a = files_a_with_path
        files_b = files_b_with_path
    
    # 集合运算
    # 交集：两个文件夹都有的文件
    common_files = files_a & files_b
    
    # 差集 (A - B)：只在 A 中有的文件
    only_in_a = files_a - files_b
    
    # 差集 (B - A)：只在 B 中有的文件
    only_in_b = files_b - files_a
    
    # 并集：所有出现过的文件
    all_files = files_a | files_b
    
    return {
        "count_a": len(files_a),
        "count_b": len(files_b),
        "common": common_files,
        "only_in_a": only_in_a,
        "only_in_b": only_in_b,
        "total_unique": len(all_files)
    }

def folder_cmp(folder_a: str, folder_b: str, to_result: str = None, only_file_name: bool = True):
    result = compare_folders(folder_a, folder_b, only_file_name)
    if to_result:
        with open(to_result, "w", encoding="utf-8") as f:
            f.write("文件夹比较结果\n")
            f.write("="*30 + "\n")
            f.write(f"文件夹{folder_a}文件数: {result['count_a']}\n")
            f.write(f"文件夹{folder_b}文件数: {result['count_b']}\n")
            f.write(f"仅在{folder_a}的文件数: {len(result['only_in_a'])}\n")
            f.write(f"仅在{folder_b}的文件数: {len(result['only_in_b'])}\n")
            f.write(f"共同文件数: {len(result['common'])}\n")
            f.write(f"\n仅在文件夹{folder_a}:\n")
            for file in sorted(result['only_in_a']):
                f.write(f"  {file}\n")
            f.write(f"\n仅在文件夹{folder_b}:\n")
            for file in sorted(result['only_in_b']):
                f.write(f"  {file}\n")
            f.write("\n共同文件:\n")
            for file in sorted(result['common']):
                f.write(f"  {file}\n")
    else:
        print(f"\n📁 文件夹比较结果:")
        print(f"{'='*40}")
        print(f"文件夹{folder_a}文件数: {result['count_a']}")
        print(f"文件夹{folder_b}文件数: {result['count_b']}")
        print(f"共同文件数: {len(result['common'])}")
        print(f"仅在{folder_a}的文件: {len(result['only_in_a'])}")
        print(f"仅在{folder_b}的文件: {len(result['only_in_b'])}")
        print(f"总唯一文件数: {result['total_unique']}")
        print(f"\n🤝 共同文件 ({len(result['common'])}):")
        for file in sorted(result['common']):
            print(f"  • {file}")
        print(f"\n📁 仅在文件夹{folder_a} ({len(result['only_in_a'])}):")
        for file in sorted(result['only_in_a']):
            print(f"  • {file}")
        print(f"\n📁 仅在文件夹{folder_b} ({len(result['only_in_b'])}):")
        for file in sorted(result['only_in_b']):
            print(f"  • {file}")


if __name__ == "__main__":
    pass