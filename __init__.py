from .sampler_pipe_in import SamplerPipeIn
from .sampler_pipe_out import SamplerPipeOut
from .vae_names import VAENames

NODE_CLASS_MAPPINGS = {
    "VAENames": VAENames,
    "SamplerPipeIn": SamplerPipeIn,
    "SamplerPipeOut": SamplerPipeOut,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "VAENames": "VAE Names",
    "SamplerPipeIn": "Sampler Pipe In",
    "SamplerPipeOut": "Sampler Pipe Out",
}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]
