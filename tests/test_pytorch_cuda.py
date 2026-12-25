import pytest
import torch


@pytest.mark.parametrize("device", ["cpu", "cuda"])
def test_matmul(device: str):
    if device == "cuda" and not torch.cuda.is_available():
        pytest.skip("CUDA not available")

    x = torch.randn(512, 512, device=device)
    y = x @ x
    if device == "cuda":
        torch.cuda.synchronize()

    assert y.device.type == device
    assert y.shape == (512, 512)
    assert torch.isfinite(y).all()