"""Small runtime helpers used by diagnostics and tests."""

from __future__ import annotations

import torch


def cuda_summary() -> dict[str, object]:
    """Return a serialisable summary of the installed PyTorch runtime."""

    available = torch.cuda.is_available()
    summary: dict[str, object] = {
        "torch_version": torch.__version__,
        "cuda_available": available,
        "torch_cuda_version": torch.version.cuda,
        "device_count": torch.cuda.device_count() if available else 0,
    }
    if available:
        summary["device_name"] = torch.cuda.get_device_name(0)
    return summary

