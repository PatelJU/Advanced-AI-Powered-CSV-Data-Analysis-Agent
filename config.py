import os

# Path to the LLM model
# Make sure to download the model and place it in the models/ directory
MODEL_PATH = os.path.join("models", "Phi-3.5-mini-instruct-Q5_K_M.gguf")

# LLM settings
N_GPU_LAYERS = 1  # Change this value based on your hardware
N_BATCH = 512  # Should be between 1 and n_ctx, consider the amount of VRAM available
N_CTX = 4096  # The context window size
MAX_TOKENS = 2048 # The maximum number of tokens to generate

# Temperature for the model
TEMPERATURE = 0.2

# Top K for the model
TOP_K = 30
# Function to check if the model path is configured
def is_model_path_configured():
    """
    Checks if the model path is configured and if the file exists.
    """
    # Check if the MODEL_PATH is set and not empty
    if not MODEL_PATH:
        return False

    # Check if the file exists
    return os.path.exists(MODEL_PATH)
