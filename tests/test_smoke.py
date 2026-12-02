import torch


def test_torch_cpu_operation() -> None:
    result = torch.tensor([2.0, 3.0]) @ torch.tensor([4.0, 5.0])
    assert result.item() == 23.0


def test_cuda_operation_when_available() -> None:
    if not torch.cuda.is_available():
        return
    left = torch.tensor([[1.0, 2.0]], device="cuda")
    right = torch.tensor([[3.0], [4.0]], device="cuda")
    result = left @ right
    assert result.item() == 11.0

