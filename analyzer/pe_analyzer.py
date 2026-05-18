import pefile

def analyze_pe(file_path):

    pe = pefile.PE(file_path)

    # Entry point
    entry_point = hex(pe.OPTIONAL_HEADER.AddressOfEntryPoint)

    # Image base
    image_base = hex(pe.OPTIONAL_HEADER.ImageBase)

    # Imported APIs
    imports = []

    if hasattr(pe, "DIRECTORY_ENTRY_IMPORT"):
        for entry in pe.DIRECTORY_ENTRY_IMPORT:
            for imp in entry.imports:
                if imp.name:
                    imports.append(imp.name.decode())

    return {
        "EntryPoint": entry_point,
        "ImageBase": image_base,
        "ImportedAPIs": imports[:30]
    }