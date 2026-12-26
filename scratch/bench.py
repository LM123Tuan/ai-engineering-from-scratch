import time
import torch

a = torch.randn(6000, 6000)
b = torch.randn(6000, 6000)

start = time.time()
c = a @ b
print(f"CPU {time.time() - start:.3f}s")
