import os
import hashlib

def get_file_md5(file_path: str) -> str:
    """计算单个文件MD5"""
    md5 = hashlib.md5()
    with open(file_path, "rb") as f:
        while chunk := f.read(65536):
            md5.update(chunk)
    return md5.hexdigest()

def scan_folder(base_dir: str) -> dict:
    """扫描文件夹，返回 {相对路径: md5}"""
    file_map = {}
    for root, _, files in os.walk(base_dir):
        for name in files:
            full_path = os.path.join(root, name)
            rel_path = os.path.relpath(full_path, base_dir)
            file_map[rel_path] = get_file_md5(full_path)
    return file_map

if __name__ == "__main__":
    # ========== 修改这里的两个目录 ==========
    dir1 = r"D:\Collector_data\guangzhou_gbrc\2025-01-18"
    dir2 = r"C:\Users\Dell\Desktop\2025-01-18"
    # ========================================

    map1 = scan_folder(dir1)
    map2 = scan_folder(dir2)

    keys1 = set(map1.keys())
    keys2 = set(map2.keys())

    only_in_1 = keys1 - keys2
    only_in_2 = keys2 - keys1
    both = keys1 & keys2
    diff = [k for k in both if map1[k] != map2[k]]
    same = [k for k in both if map1[k] == map2[k]]

    print("===== 只在第一个目录【dir1】存在 =====")
    for p in sorted(only_in_1):
        print(p)

    print("\n===== 只在第二个目录【dir2】存在 =====")
    for p in sorted(only_in_2):
        print(p)

    print("\n===== 两边都有，但MD5不一致（内容不同） =====")
    for p in sorted(diff):
        print(f"{p} | md51={map1[p]} | md52={map2[p]}")

    print("\n===== 内容完全一致的文件 =====")
    for p in sorted(same):
        print(p)
