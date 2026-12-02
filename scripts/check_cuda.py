"""Verify PyTorch CUDA availability and run a small GPU operation."""

from __future__ import annotations

import sys

import torch


def main() -> int:
    print(f"torch_version={torch.__version__}")
    print(f"torch_cuda_version={torch.version.cuda}")
    available = torch.cuda.is_available()
    print(f"cuda_available={available}")
    if not available:
        print("cuda_operation=SKIPPED")
        return 1

    print(f"device_count={torch.cuda.device_count()}")
    print(f"device_name={torch.cuda.get_device_name(0)}")
    left = torch.tensor([[1.0, 2.0]], device="cuda")
    right = torch.tensor([[3.0], [4.0]], device="cuda")
    result = (left @ right).item()
    torch.cuda.synchronize()
    print(f"cuda_operation=PASS result={result}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

