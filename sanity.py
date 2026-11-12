import torch
import gpytorch
import botorch

# Print versions so you can record them in the README
print("torch:   ", torch.__version__)
print("gpytorch:", gpytorch.__version__)
print("botorch: ", botorch.__version__)

# Small test tensor in double precision (the habit you'll use for all GP work)
x = torch.rand(5, 2, dtype=torch.double)
print("\nTest tensor:")
print(x)
print("dtype:", x.dtype, "| shape:", tuple(x.shape))