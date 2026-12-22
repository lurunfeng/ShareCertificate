import os
import shutil
import subprocess


def download_via_windows_native():
    # ================= 1. 配置参数 =================
    server_ip = '10.1.200.102'
    username = r'JRCC\Administrator'
    password = 'Hzjrcc@2026'

    share_path = fr'\\{server_ip}\Public'
    remote_folder = '计量采集数据（心电）'
    local_base_dir = r'F:\心电文件'

    remote_path = os.path.join(share_path, remote_folder)
    local_path = os.path.join(local_base_dir, remote_folder)

    # ================= 2. 挂载网络共享 =================
    print(f"🔄 正在尝试连接网络共享 {share_path} ...")
    cmd = f'net use "{share_path}" "{password}" /user:"{username}"'
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True)

    # 检查连接结果 (1219 表示该连接已存在，属于正常现象)
    if res.returncode != 0 and "1219" not in res.stderr:
        print(f"❌ 网络挂载失败，请检查账号密码或网络状态: {res.stderr.strip()}")
        return
    else:
        print("✅ 网络共享挂载成功！开始扫描文件...")

    # ================= 3. 扫描并复制文件 =================
    if not os.path.exists(remote_path):
        print(f"❌ 找不到远程路径：{remote_path}，请检查文件夹名称是否正确。")
        return

    success_count = 0
    skip_count = 0

    # 开始遍历目录
    for root, dirs, files in os.walk(remote_path):
        # 计算本地对应的子目录路径
        rel_path = os.path.relpath(root, remote_path)
        target_dir = os.path.join(local_path, rel_path) if rel_path != '.' else local_path

        # 如果当前目录下有 XML，才创建本地文件夹
        xml_files = [f for f in files if f.lower().endswith('.xml')]
        if xml_files:
            os.makedirs(target_dir, exist_ok=True)

        for file in files:
            src_file = os.path.join(root, file)
            dst_file = os.path.join(target_dir, file)

            if file.lower().endswith('.xml'):
                try:
                    shutil.copy2(src_file, dst_file)
                    print(f"📄 已复制: {file}")
                    success_count += 1
                except Exception as e:
                    print(f"⚠️ 复制 {file} 失败: {e}")
            else:
                skip_count += 1

    # ================= 4. 最终结果提示 =================
    print("\n" + "=" * 40)
    if success_count > 0:
        print(f"🎉 下载任务全部完成！")
        print(f"📦 成功复制了 {success_count} 个 XML 文件。")
        print(f"📁 文件保存位置: {local_path}")
    else:
        print(f"⚠️ 执行完毕，但在 {remote_folder} 及其子目录中未找到任何 XML 文件。")

    if skip_count > 0:
        print(f"⏭️ 跳过了 {skip_count} 个非 XML 格式的文件。")
    print("=" * 40)

    # ================= 5. (可选) 断开网络连接 =================
    # 如果你不想一直保持连接，可以取消下面两行的注释
    # subprocess.run(f'net use "{share_path}" /delete', shell=True)
    # print("🔒 网络共享已断开。")


if __name__ == '__main__':
    download_via_windows_native()