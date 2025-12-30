image_extensions = [
    ".png",
    ".jpg",
    ".jpeg",
    ".jpe",
    ".jfif",
    ".gif",
    ".bmp",
    ".dib",
    ".tiff",
    ".tif",
    ".webp",
    ".svg",
    ".ico",
    ".heic",
    ".heif",
    ".raw",
    ".cr2",
    ".nef",
    ".orf",
    ".sr2",
    ".psd",
    ".ai",
    ".eps",
]

document_extensions = [
    ".pdf",
    ".doc",
    ".docx",
    ".txt",
    ".rtf",
    ".odt",
    ".pages",
    ".xls",
    ".xlsx",
    ".csv",
    ".ods",
    ".numbers",
    ".ppt",
    ".pptx",
    ".odp",
    ".key",
    ".md",
    ".tex",
    ".epub",
    ".mobi",
    ".azw",
    ".azw3",
]

video_extensions = [
    ".mp4",
    ".avi",
    ".mov",
    ".wmv",
    ".flv",
    ".webm",
    ".mkv",
    ".m4v",
    ".mpg",
    ".mpeg",
    ".3gp",
    ".ogv",
    ".vob",
    ".ts",
    ".m2ts",
]

audio_extensions = [
    ".mp3",
    ".wav",
    ".flac",
    ".aac",
    ".ogg",
    ".wma",
    ".m4a",
    ".opus",
    ".amr",
    ".aiff",
    ".au",
    ".ra",
    ".mid",
    ".midi",
]

archive_extensions = [
    ".zip",
    ".rar",
    ".7z",
    ".tar",
    ".gz",
    ".bz2",
    ".xz",
    ".iso",
    ".dmg",
    ".pkg",
    ".deb",
    ".rpm",
    ".cab",
    ".ace",
    ".arc",
]

executable_extensions = [
    ".exe",
    ".msi",
    ".dmg",
    ".pkg",
    ".deb",
    ".rpm",
    ".app",
    ".bat",
    ".cmd",
    ".sh",
    ".run",
    ".bin",
    ".apk",
    ".ipa",
]


def get_extension_to_folder(extension):
    extension = extension.lower()

    if extension in image_extensions:
        return "Images"

    elif extension in document_extensions:
        return "Documents"

    elif extension in video_extensions:
        return "Videos"

    elif extension in audio_extensions:
        return "Audio"

    elif extension in archive_extensions:
        return "Archives"

    elif extension in executable_extensions:
        return "Executables"

    else:
        return "Others"
