# utils/metadata_loader.py
# Developer: Encrypter15 (encrypter15@gmail.com)
# License: MIT
# Description: Loads book metadata from JSON files for KDP submission.
# Version: 1.0.0
# Recent Changes:
# - 1.0.0 (2025-08-25): Initial implementation to load JSON metadata files.
# - 1.0.1 (2025-08-26): Planned - Add validation for required metadata fields.
# - 1.0.2 (2025-08-27): Planned - Support YAML metadata files as an alternative format.

import json

def load_metadata(metadata_path):
    """
    Loads book metadata from a JSON file.
    
    Args:
        metadata_path: Path to the JSON file.
    
    Returns:
        Dictionary containing book metadata.
    """
    with open(metadata_path) as f:
        return json.load(f)
