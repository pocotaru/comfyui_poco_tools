import folder_paths


class VAENames:
    """
    Returns the selected VAE name as a string.
    Useful for passing VAE selection through switches and pipes
    before loading, to avoid loading multiple VAEs into VRAM.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "vae_name": (folder_paths.get_filename_list("vae"),),
            }
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("vae_name",)
    FUNCTION = "execute"
    CATEGORY = "utils/selectors"

    def execute(self, vae_name):
        return (vae_name,)
