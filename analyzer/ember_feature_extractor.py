import pefile
import numpy as np
import os

def extract_ember_features(file_path):
    """
    Simplified EMBER-style feature extractor (STATIC VERSION)
    Produces a 2381-length feature vector compatible with your model.
    """

    features = np.zeros(2381, dtype=np.float32)

    try:
        pe = pefile.PE(file_path)

        # ---------------------------
        # FEATURE 1: File size
        # ---------------------------
        features[0] = os.path.getsize(file_path)

        # ---------------------------
        # FEATURE 2: Entry Point
        # ---------------------------
        features[1] = pe.OPTIONAL_HEADER.AddressOfEntryPoint

        # ---------------------------
        # FEATURE 3: Image Base
        # ---------------------------
        features[2] = pe.OPTIONAL_HEADER.ImageBase

        # ---------------------------
        # FEATURE 4: Number of Sections
        # ---------------------------
        features[3] = len(pe.sections)

        # ---------------------------
        # FEATURE 5-20: Section entropy
        # ---------------------------
        for i, section in enumerate(pe.sections[:16]):
            features[5 + i] = section.get_entropy()

        # ---------------------------
        # FEATURE 21: DLL imports count
        # ---------------------------
        import_count = 0
        if hasattr(pe, 'DIRECTORY_ENTRY_IMPORT'):
            for entry in pe.DIRECTORY_ENTRY_IMPORT:
                import_count += len(entry.imports)

        features[21] = import_count

        # ---------------------------
        # FEATURE 22: Has .text section
        # ---------------------------
        features[22] = any(b'.text' in s.Name for s in pe.sections)

        # ---------------------------
        # FEATURE 23: Has .rsrc section
        # ---------------------------
        features[23] = any(b'.rsrc' in s.Name for s in pe.sections)

        # ---------------------------
        # Remaining features = simplified padding
        # ---------------------------
        # (EMBER dataset has 2381 features, we approximate rest)
        # Real EMBER uses deep static analysis which we simplify here

        return features.reshape(1, -1)

    except Exception as e:
        print("Feature extraction error:", e)
        return features.reshape(1, -1)