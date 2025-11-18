#!/usr/bin/env python3
"""
myapp - PyBoot 应用入口

A PyBoot application named myapp
"""

import sys
import pathlib
from pyboot.dataflow.boot import ApplicationBoot

def main():
    print("🚀 启动Web应用 myapp ...")
    print("📦 包名: myapp")
    
    # 运行应用    
    proj_root = pathlib.Path.cwd()          # 假设 cli 就在项目根
    sys.path.insert(0, str(proj_root)) 
    ApplicationBoot.Start()

if __name__ == "__main__":
    main()