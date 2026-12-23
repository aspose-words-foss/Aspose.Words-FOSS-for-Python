"""Port of FsPathUtil: the files of a folder, optionally with its subfolders."""

import os


def get_files_from_folder(folderPath: str, scanSubfolders: bool) -> list[str]:
    if folderPath is None:
        # Directory.GetFiles(null) throws ArgumentNullException; os.scandir(None) would list the working directory.
        raise TypeError("Value cannot be null. (Parameter 'path')")

    files: list[str] = []

    if scanSubfolders:
        get_files_from_folder_core(files, folderPath)
    else:
        # Directory.GetFiles: every entry that is not a directory, links followed.
        with os.scandir(folderPath) as entries:
            files.extend(entry.path for entry in entries if not entry.is_dir())

    return files


def get_files_from_folder_core(files: list[str], folderPath: str) -> None:
    subfolder_paths: list[str] = []

    # Directory.GetFiles, then Directory.GetDirectories, in one listing.
    with os.scandir(folderPath) as entries:
        for entry in entries:
            if entry.is_dir():
                subfolder_paths.append(entry.path)
            else:
                files.append(entry.path)

    for subfolder_path in subfolder_paths:
        get_files_from_folder_core(files, subfolder_path)