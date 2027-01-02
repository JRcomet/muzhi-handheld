"""在 Mac 上跑原作者的存档测试。

原测试（ios/Tests/test_session.py）只会在 iPhone 模拟器里跑。这里换成 Mac 版的编译参数，
直接在 Mac 上启动，用来确认合进来的存档修复在 Mac 版里也有效。

先编好 Mac 版，再在源码根目录运行：python3 -B mine/tests/mac_saves.py
"""
import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path.cwd()
IOS = ROOT / "ios"


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


mac = load("mac_build", IOS / "Mac/build.py")
upstream = load("upstream_session", IOS / "Tests/test_session.py")


class MacSaves(upstream.Session):
    # 原测试没找到模拟器用的核心就会跳过，这里用的是 Mac 版的核心
    __unittest_skip__ = False

    @classmethod
    def setUpClass(cls):
        work = tempfile.TemporaryDirectory()
        cls.addClassCleanup(work.cleanup)
        cls.work = Path(work.name)
        engine = sorted((IOS / "Platform/Engine").glob("*.swift"))
        command = [*mac.SWIFT, "-I", IOS / "Platform/Core", "-module-name", "PlatformKit", *engine,
                   IOS / "Tests/SessionProbe.swift", mac.WORK / "Driver.o", mac.WORK / "libmgba.a",
                   "-framework", "CoreFoundation", "-lz", "-o", cls.work / "check"]
        subprocess.run([str(c) for c in command], check=True)

    def play(self, *steps):
        command = [self.work / "check", self.storage, self.rom, *steps]
        run = subprocess.run([str(c) for c in command], text=True, capture_output=True, timeout=300)
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
        return run.stdout


if __name__ == "__main__":
    unittest.main(verbosity=2)
