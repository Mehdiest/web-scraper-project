import yaml


def load_config(path="config.yaml"):
    """
    Load YAML configuration for the entire pipeline.
    """
    with open(path, "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)

    return config