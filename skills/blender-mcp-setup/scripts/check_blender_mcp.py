#!/usr/bin/env python3
"""Blender MCP 环境自检 + 端到端连通测试。

用法:
    python check_blender_mcp.py          # 基础检查: Blender 安装 / uvx / 插件文件 / 端口监听
    python check_blender_mcp.py --full   # 追加完整 MCP 协议调用 (initialize -> tools/list -> get_scene_info)

退出码: 0 全部通过, 1 存在问题。
"""

import argparse
import glob
import json
import os
import queue
import shutil
import socket
import subprocess
import sys
import threading

PORT = 9876


def find_blender_installs():
    found = []
    for root in (
        r"C:\Program Files\Blender Foundation",
        r"C:\Program Files (x86)\Blender Foundation",
    ):
        if os.path.isdir(root):
            found += glob.glob(os.path.join(root, "Blender*", "blender.exe"))
    return sorted(set(found))


def find_uvx():
    candidate = os.path.expanduser(os.path.join("~", ".local", "bin", "uvx.exe"))
    if os.path.isfile(candidate):
        return candidate
    return shutil.which("uvx")


def find_addon_files():
    base = os.path.join(os.environ.get("APPDATA", ""), "Blender Foundation", "Blender")
    if not os.path.isdir(base):
        return []
    return sorted(glob.glob(os.path.join(base, "*", "scripts", "addons", "blender_mcp.py")))


def port_open(host="127.0.0.1", port=PORT, timeout=2.0):
    sock = socket.socket()
    sock.settimeout(timeout)
    try:
        return sock.connect_ex((host, port)) == 0
    finally:
        sock.close()


def mcp_full_test(uvx, timeout=120):
    """模拟 MCP 客户端走完整协议。注意: Windows 下 select 不能用于管道, 必须线程+队列读。"""
    env = dict(os.environ, BLENDER_HOST="localhost", BLENDER_PORT=str(PORT))
    proc = subprocess.Popen(
        [uvx, "mcp-for-blender"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
        text=True,
        bufsize=1,
        env=env,
    )
    lines = queue.Queue()
    threading.Thread(target=lambda: [lines.put(line) for line in proc.stdout], daemon=True).start()

    def send(obj):
        proc.stdin.write(json.dumps(obj) + "\n")
        proc.stdin.flush()

    def recv():
        while True:
            line = lines.get(timeout=timeout)
            if line.strip():
                return json.loads(line)

    try:
        send({
            "jsonrpc": "2.0", "id": 1, "method": "initialize",
            "params": {
                "protocolVersion": "2024-11-05",
                "capabilities": {},
                "clientInfo": {"name": "skill-selfcheck", "version": "1.0"},
            },
        })
        init = recv()
        send({"jsonrpc": "2.0", "method": "notifications/initialized"})
        send({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})
        tools = [t["name"] for t in recv()["result"]["tools"]]
        send({
            "jsonrpc": "2.0", "id": 3, "method": "tools/call",
            "params": {"name": "get_scene_info", "arguments": {}},
        })
        scene = recv()["result"]["content"][0]["text"]
        return {"server": init["result"]["serverInfo"], "tools": tools, "scene": scene}
    finally:
        proc.terminate()


def main():
    parser = argparse.ArgumentParser(description="Blender MCP 环境自检")
    parser.add_argument("--full", action="store_true", help="追加端到端 MCP 调用测试")
    args = parser.parse_args()

    healthy = True
    print("== Blender MCP 环境自检 ==\n")

    installs = find_blender_installs()
    if installs:
        print("[OK] Blender 安装:")
        for path in installs:
            print("       " + path)
    else:
        healthy = False
        print("[FAIL] 未找到 Blender（检查 C:\\Program Files\\Blender Foundation）")

    uvx = find_uvx()
    if uvx:
        print("[OK] uvx: " + uvx)
    else:
        healthy = False
        print("[FAIL] 未找到 uvx —— 安装 uv: winget install --id=astral-sh.uv -e")

    addons = find_addon_files()
    if addons:
        print("[OK] 插件文件:")
        for path in addons:
            print("       " + path)
    else:
        healthy = False
        print("[FAIL] 未找到 blender_mcp.py —— 执行: uvx mcp-for-blender install-addon --addons-dir <Blender addons 目录>")

    listening = port_open()
    if listening:
        print("[OK] 端口 %d 已监听（Blender 插件服务运行中）" % PORT)
    else:
        healthy = False
        print("[FAIL] 端口 %d 无监听 —— 打开 Blender (GUI)，在「插件」里勾选 MCP for Blender；"
              "或 3D 视图按 N，在 MCP for Blender 标签页点 Connect to Claude" % PORT)

    if args.full and listening and uvx:
        print("\n== 端到端 MCP 调用 ==")
        try:
            result = mcp_full_test(uvx)
            print("[OK] serverInfo: %s" % result["server"])
            print("[OK] 工具 (%d): %s" % (len(result["tools"]), ", ".join(result["tools"])))
            print("[OK] 场景读取:")
            print(result["scene"])
        except Exception as exc:  # noqa: BLE001 - 自检脚本需要兜住所有异常
            healthy = False
            print("[FAIL] MCP 调用失败: %r" % (exc,))
            print("       排查: Blender 是否 GUI 运行、插件是否启用、9876 是否被占用")

    print("\n结果: " + ("全部通过 ✅" if healthy else "存在问题，按上面提示处理"))
    return 0 if healthy else 1


if __name__ == "__main__":
    sys.exit(main())
