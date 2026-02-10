import folder_paths


class SamplerPipeIn:
    """
    Bundles sampler-related settings into a single SAMPLER_PIPE output.
    Fixed 8 slots: seed, steps, cfg, sampler, scheduler, denoise, ckpt_name, vae_name.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "seed": ("INT", {"default": 0, "min": 0, "max": 0xFFFFFFFFFFFFFFFF}),
                "steps": ("INT", {"default": 20, "min": 1, "max": 10000}),
                "cfg": ("FLOAT", {"default": 7.0, "min": 0.0, "max": 100.0, "step": 0.1}),
                "sampler_name": (
                    (
                        folder_paths.get_filename_list("sampler")
                        if hasattr(folder_paths, "get_filename_list")
                        and "sampler" in folder_paths.folder_names_and_paths
                        else [
                            "euler",
                            "euler_ancestral",
                            "heun",
                            "heunpp2",
                            "dpm_2",
                            "dpm_2_ancestral",
                            "lms",
                            "dpm_fast",
                            "dpm_adaptive",
                            "dpmpp_2s_ancestral",
                            "dpmpp_sde",
                            "dpmpp_sde_gpu",
                            "dpmpp_2m",
                            "dpmpp_2m_sde",
                            "dpmpp_2m_sde_gpu",
                            "dpmpp_3m_sde",
                            "dpmpp_3m_sde_gpu",
                            "ddpm",
                            "lcm",
                            "ddim",
                            "uni_pc",
                            "uni_pc_bh2",
                        ]
                    ),
                ),
                "scheduler": (["normal", "karras", "exponential", "sgm_uniform", "simple", "ddim_uniform", "beta"],),
                "denoise": ("FLOAT", {"default": 1.0, "min": 0.0, "max": 1.0, "step": 0.01}),
                "ckpt_name": (folder_paths.get_filename_list("checkpoints"),),
                "vae_name": (folder_paths.get_filename_list("vae"),),
            },
        }

    RETURN_TYPES = ("SAMPLER_PIPE",)
    RETURN_NAMES = ("sampler_pipe",)
    FUNCTION = "execute"
    CATEGORY = "utils/pipe"

    def execute(self, seed, steps, cfg, sampler_name, scheduler, denoise, ckpt_name, vae_name):
        pipe = {
            "seed": seed,
            "steps": steps,
            "cfg": cfg,
            "sampler_name": sampler_name,
            "scheduler": scheduler,
            "denoise": denoise,
            "ckpt_name": ckpt_name,
            "vae_name": vae_name,
        }
        return (pipe,)
