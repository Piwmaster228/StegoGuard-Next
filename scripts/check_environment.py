"""Print host, Python, storage and PyTorch environment diagnostics."""

from __future__ import annotations

import platform
import shutil
import subprocess
import sys

import psutil


def main() -> int:
    print(f"os={platform.platform()}")
    print(f"python={sys.version.split()[0]}")
    print(f"cpu={platform.processor() or 'unavailable'}")
    print(f"cpu_logical_cores={psutil.cpu_count(logical=True)}")
    memory = psutil.virtual_memory()
    print(f"ram_total_gb={memory.total / 1024**3:.2f}")
    print(f"ram_available_gb={memory.available / 1024**3:.2f}")
    for drive in sorted({"C:/", "D:/"}):
        try:
            usage = shutil.disk_usage(drive)
        except OSError as exc:
            print(f"disk_{drive[0]}=ERROR {exc}")
        else:
            print(f"disk_{drive[0]}_free_gb={usage.free / 1024**3:.2f}")
    nvidia_smi = shutil.which("nvidia-smi")
    if nvidia_smi:
        query = [
            nvidia_smi,
            "--query-gpu=name,driver_version,memory.total,memory.free",
            "--format=csv,noheader,nounits",
        ]
        try:
            output = subprocess.check_output(query, text=True, stderr=subprocess.STDOUT).strip()
        except (OSError, subprocess.CalledProcessError) as exc:
            print(f"nvidia_smi=ERROR {exc}")
        else:
            print(f"nvidia_smi={output or 'no_gpu_reported'}")
    else:
        print("nvidia_smi=NOT_FOUND")
    try:
        import torch
    except ImportError:
        print("torch=NOT_INSTALLED")
    else:
        print(f"torch={torch.__version__}")
        print(f"torch_cuda={torch.version.cuda}")
        print(f"cuda_available={torch.cuda.is_available()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

