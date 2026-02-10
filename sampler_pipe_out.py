class SamplerPipeOut:
    """
    Unpacks a SAMPLER_PIPE into individual outputs.
    Fixed 8 slots: seed, steps, cfg, sampler, scheduler, denoise, ckpt_name, vae_name.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "sampler_pipe": ("SAMPLER_PIPE",),
            },
        }

    RETURN_TYPES = ("INT", "INT", "FLOAT", "STRING", "STRING", "FLOAT", "STRING", "STRING")
    RETURN_NAMES = ("seed", "steps", "cfg", "sampler_name", "scheduler", "denoise", "ckpt_name", "vae_name")
    FUNCTION = "execute"
    CATEGORY = "utils/pipe"

    def execute(self, sampler_pipe):
        return (
            sampler_pipe.get("seed", 0),
            sampler_pipe.get("steps", 20),
            sampler_pipe.get("cfg", 7.0),
            sampler_pipe.get("sampler_name", "euler"),
            sampler_pipe.get("scheduler", "normal"),
            sampler_pipe.get("denoise", 1.0),
            sampler_pipe.get("ckpt_name", ""),
            sampler_pipe.get("vae_name", ""),
        )
