import atexit
import json
import os
import shutil
import sys
import zipfile
from pathlib import Path


if getattr(sys, "frozen", False):
    ROOT_DIR = Path(sys.executable).resolve().parent
else:
    ROOT_DIR = Path(__file__).resolve().parent

data_dir = ROOT_DIR / "data"
mods_dir = ROOT_DIR / "modsLibrary"
game_dir = None
temp_dir = ROOT_DIR / "data" / "temp"
presets_dir = data_dir / "presets"
last_error = ""


def getJsonTemplate(requested):
    if requested == "main":
        return {"game_dir": "", "theme": {}, "settings": {"deleteSourceOnImport": False, "disableModsOnExit": False, "launchArguments": ""}}
    return {}


def _merge_defaults(value, defaults):
    if not isinstance(value, dict):
        value = {}
    for key, default in defaults.items():
        if key not in value:
            value[key] = default
        elif isinstance(default, dict):
            value[key] = _merge_defaults(value[key], default)
    return value


def handleData():
    data_dir.mkdir(parents=True, exist_ok=True)
    path = data_dir / "data.json"
    try:
        with path.open("r", encoding="utf-8") as file:
            table = json.load(file)
    except (OSError, json.JSONDecodeError):
        table = {}
    settings = table.get("settings")
    if isinstance(settings, dict):
        settings.pop("conflictDetection", None)
    table = _merge_defaults(table, getJsonTemplate("main"))
    with path.open("w", encoding="utf-8") as file:
        json.dump(table, file, indent=4)
    return table


def saveData(table):
    data_dir.mkdir(parents=True, exist_ok=True)
    with (data_dir / "data.json").open("w", encoding="utf-8") as file:
        json.dump(table, file, indent=4)


def getSetting(name, default=None):
    return handleData().get("settings", {}).get(name, default)


def setSetting(name, value):
    table = handleData()
    table.setdefault("settings", {})[name] = value
    saveData(table)


def isValidGameDir():
    return bool(game_dir and (game_dir / "tlou-ii.exe").is_file())


def _ensure_directories():
    global data_dir, mods_dir, presets_dir, temp_dir
    data_dir.mkdir(parents=True, exist_ok=True)
    mods_dir.mkdir(parents=True, exist_ok=True)
    presets_dir.mkdir(parents=True, exist_ok=True)
    temp_dir.mkdir(parents=True, exist_ok=True)


def _read_json(path, default):
    try:
        with path.open("r", encoding="utf-8") as file:
            result = json.load(file)
        return result if isinstance(result, type(default)) else default.copy()
    except (OSError, json.JSONDecodeError):
        return default.copy()


def handleActiveMods():
    _ensure_directories()
    active_path = data_dir / "activeMods.json"
    links_path = data_dir / "modLinks.json"
    active = _read_json(active_path, {})
    links = _read_json(links_path, {})
    for zip_name, psarc_name in list(links.items()):
        zip_missing = not (mods_dir / zip_name).is_file()
        psarc_missing = not game_dir or not (game_dir / "mods" / psarc_name).exists()
        if zip_missing or psarc_missing:
            links.pop(zip_name, None)
            if game_dir:
                (game_dir / "mods" / psarc_name).unlink(missing_ok=True)
            active[zip_name] = False
    for archive in sorted(mods_dir.glob("*.zip")):
        active.setdefault(archive.name, False)
    for name in list(active):
        if not (mods_dir / name).is_file():
            active.pop(name, None)
        elif active[name] and name not in links:
            active[name] = False
    active = dict(sorted(active.items()))
    for path, contents in ((active_path, active), (links_path, links)):
        with path.open("w", encoding="utf-8") as file:
            json.dump(contents, file, indent=4)
    return active


def copyMod(src, dst):
    _ensure_directories()
    extract_dir = temp_dir / Path(src).stem
    shutil.rmtree(extract_dir, ignore_errors=True)
    extract_dir.mkdir(parents=True, exist_ok=True)
    try:
        with zipfile.ZipFile(src, "r") as archive:
            archive.extractall(extract_dir)
    except (zipfile.BadZipFile, OSError):
        shutil.rmtree(extract_dir, ignore_errors=True)
        return None
    psarc_files = [path for path in extract_dir.rglob("*") if path.is_file() and path.suffix.lower() == ".psarc"]
    if len(psarc_files) != 1:
        shutil.rmtree(extract_dir, ignore_errors=True)
        return None
    source = psarc_files[0]
    try:
        destination = Path(dst) / source.name
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.unlink(missing_ok=True)
        os.link(source, destination)
    except OSError as exc:
        try:
            shutil.copy2(source, destination)
        except OSError as copy_exc:
            global last_error
            last_error = f"Could not copy the mod into the game folder: {copy_exc}"
            shutil.rmtree(extract_dir, ignore_errors=True)
            return None
    shutil.rmtree(extract_dir, ignore_errors=True)
    return source.name


def toggleMod(modName, value):
    global last_error
    last_error = ""
    _ensure_directories()
    if not game_dir or not isValidGameDir():
        last_error = "Choose a valid game folder containing tlou-ii.exe first."
        return False
    active_path = data_dir / "activeMods.json"
    links_path = data_dir / "modLinks.json"
    active = _read_json(active_path, {})
    links = _read_json(links_path, {})
    if value:
        if not (mods_dir / modName).is_file():
            last_error = f"The mod archive was not found: {modName}"
            return False
        psarc_name = copyMod(mods_dir / modName, game_dir / "mods")
        if not psarc_name:
            if not last_error:
                last_error = f"Could not install {modName}. Make sure its ZIP contains exactly one .psarc file."
            return False
        links[modName] = psarc_name
        active[modName] = True
    else:
        active[modName] = False
        psarc_name = links.pop(modName, None)
        if psarc_name:
            try:
                (game_dir / "mods" / psarc_name).unlink(missing_ok=True)
            except OSError as exc:
                last_error = f"Could not remove the mod from the game folder: {exc}"
                return False
    for path, contents in ((active_path, active), (links_path, links)):
        with path.open("w", encoding="utf-8") as file:
            json.dump(contents, file, indent=4)
    return True


def disableAllMods():
    _ensure_directories()
    active_path, links_path = data_dir / "activeMods.json", data_dir / "modLinks.json"
    active, links = _read_json(active_path, {}), _read_json(links_path, {})
    if game_dir:
        for psarc_name in links.values():
            (game_dir / "mods" / psarc_name).unlink(missing_ok=True)
    for name in active:
        active[name] = False
    links.clear()
    for path, contents in ((active_path, active), (links_path, links)):
        with path.open("w", encoding="utf-8") as file:
            json.dump(contents, file, indent=4)
    return True


def addModFromPsarc(modPath):
    _ensure_directories()
    modPath = Path(modPath)
    if not modPath.is_file() or modPath.suffix.lower() != ".psarc":
        return False
    zip_path = mods_dir / f"{modPath.stem}.zip"
    metadata = {"Title": modPath.stem, "Description": ""}
    try:
        with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
            archive.write(modPath, arcname=modPath.name)
            archive.writestr("metadata.json", json.dumps(metadata, indent=4))
        if getSetting("deleteSourceOnImport", False):
            modPath.unlink(missing_ok=True)
        return True
    except OSError:
        zip_path.unlink(missing_ok=True)
        return False


def createPreset(presetName, overwrite=True):
    _ensure_directories()
    invalid = str.maketrans("", "", '<>:"/\\|?*.')
    presetName = str(presetName).translate(invalid).strip()
    if not presetName:
        return False
    folder = presets_dir / presetName
    if folder.exists() and not overwrite:
        return False
    folder.mkdir(parents=True, exist_ok=True)
    source = data_dir / "activeMods.json"
    if not source.exists():
        handleActiveMods()
    try:
        shutil.copy2(source, folder / "activeMods.json")
        return True
    except OSError:
        return False


def deletePreset(presetName):
    folder = presets_dir / str(presetName)
    if not folder.is_dir():
        return False
    try:
        shutil.rmtree(folder)
        return True
    except OSError as exc:
        global last_error
        last_error = f"Could not remove profile: {exc}"
        return False


def listPresets():
    _ensure_directories()
    return sorted((folder.name for folder in presets_dir.iterdir() if folder.is_dir() and (folder / "activeMods.json").is_file()), key=str.casefold)


def loadPreset(presetName):
    folder = presets_dir / str(presetName)
    source = folder / "activeMods.json"
    if not folder.is_dir() or not source.is_file() or not game_dir or not isValidGameDir():
        return False
    try:
        with source.open("r", encoding="utf-8") as file:
            preset = json.load(file)
    except (OSError, json.JSONDecodeError):
        return False
    disableAllMods()
    for name, enabled in preset.items():
        if enabled and not toggleMod(name, True):
            continue
    handleActiveMods()
    return True


def getModMetadata(modName):
    _ensure_directories()
    archive_path = mods_dir / modName
    extraction = temp_dir / "metadata" / archive_path.stem
    metadata, image_path = None, None
    try:
        with zipfile.ZipFile(archive_path) as archive:
            for info in archive.infolist():
                if info.is_dir():
                    continue
                filename = Path(info.filename).name.lower()
                if filename == "metadata.json" and metadata is None:
                    try:
                        metadata = json.loads(archive.read(info).decode("utf-8"))
                    except (json.JSONDecodeError, UnicodeDecodeError):
                        pass
                elif filename in ("image.png", "image.jpg", "image.jpeg", "image.webp") and image_path is None:
                    extraction.mkdir(parents=True, exist_ok=True)
                    image_path = extraction / filename
                    with archive.open(info) as source, image_path.open("wb") as target:
                        shutil.copyfileobj(source, target)
    except (OSError, zipfile.BadZipFile):
        return None, None
    return metadata, image_path


def getModTitle(modName):
    """Return a non-empty ZIP metadata title, or the archive filename stem."""
    fallback = Path(modName).stem
    try:
        with zipfile.ZipFile(mods_dir / modName, "r") as archive:
            for entry in archive.infolist():
                if not entry.is_dir() and Path(entry.filename).name.lower() == "metadata.json":
                    metadata = json.loads(archive.read(entry).decode("utf-8"))
                    if isinstance(metadata, dict):
                        title = metadata.get("Title", metadata.get("title"))
                        if isinstance(title, str) and title.strip():
                            return title.strip()
                    break
    except (OSError, zipfile.BadZipFile, UnicodeDecodeError, json.JSONDecodeError):
        pass
    return fallback


def readModPackage(source_path):
    """Read editable title, description, and image content from a PSARC or ZIP."""
    source_path = Path(source_path)
    result = {"Title": "", "Description": "", "image_bytes": None, "image_suffix": None}
    if source_path.suffix.lower() == ".psarc":
        return result
    if source_path.suffix.lower() != ".zip":
        raise ValueError("Choose a .psarc or .zip file.")
    try:
        with zipfile.ZipFile(source_path, "r") as archive:
            for entry in archive.infolist():
                if entry.is_dir():
                    continue
                filename = Path(entry.filename).name.lower()
                if filename == "metadata.json":
                    try:
                        metadata = json.loads(archive.read(entry).decode("utf-8"))
                        if isinstance(metadata, dict):
                            title = metadata.get("Title", metadata.get("title"))
                            description = metadata.get("Description", metadata.get("description"))
                            if isinstance(title, str) and title.strip():
                                result["Title"] = title
                            if isinstance(description, str):
                                result["Description"] = description
                    except (UnicodeDecodeError, json.JSONDecodeError):
                        pass
                elif filename in ("image.png", "image.jpg", "image.jpeg", "image.webp") and result["image_bytes"] is None:
                    result["image_bytes"] = archive.read(entry)
                    result["image_suffix"] = Path(filename).suffix
    except zipfile.BadZipFile as exc:
        raise ValueError("This ZIP file is invalid or damaged.") from exc
    return result


def importGameMod(source_path):
    """Move one chosen game-folder PSARC into the library and clear installed state."""
    global last_error
    last_error = ""
    source_path = Path(source_path)
    if source_path.suffix.lower() != ".psarc":
        last_error = "Only PSARC files can be imported from the game mods folder."
        return False
    mod_name = f"{source_path.stem}.zip"
    if not saveModPackage(source_path, source_path.stem, "", delete_source=False):
        return False
    try:
        source_path.unlink(missing_ok=True)
    except OSError as exc:
        last_error = f"The mod was copied to the library, but the game-folder PSARC could not be removed: {exc}"
        return False

    active_path, links_path = data_dir / "activeMods.json", data_dir / "modLinks.json"
    active = _read_json(active_path, {})
    links = _read_json(links_path, {})
    matching_names = [name for name, psarc in links.items() if str(psarc).casefold() == source_path.name.casefold()]
    for name in matching_names:
        active[name] = False
        links.pop(name, None)
    active[mod_name] = False
    links.pop(mod_name, None)
    active_path.write_text(json.dumps(active, indent=4), encoding="utf-8")
    links_path.write_text(json.dumps(links, indent=4), encoding="utf-8")
    return True


def saveModPackage(source_path, title, description, image_bytes=None, image_suffix=None, delete_source=None):
    """Create/update the library ZIP while preserving other content in ZIP sources."""
    global last_error
    last_error = ""
    source_path = Path(source_path)
    _ensure_directories()
    if not source_path.is_file() or source_path.suffix.lower() not in (".zip", ".psarc"):
        last_error = "The selected source file is no longer available."
        return False
    title = str(title).strip() or source_path.stem
    description = str(description)
    destination = mods_dir / f"{source_path.stem}.zip"
    temporary = mods_dir / f".{source_path.stem}.importing.zip"
    metadata = {"Title": title, "Description": description}
    try:
        source_psarc_data = source_path.read_bytes() if source_path.suffix.lower() == ".psarc" else None
        if destination.exists():
            active = _read_json(data_dir / "activeMods.json", {})
            if active.get(destination.name):
                if not game_dir or not isValidGameDir():
                    last_error = "Choose a valid game folder before replacing an enabled mod."
                    return False
                links = _read_json(data_dir / "modLinks.json", {})
                installed = links.get(destination.name)
                installed_path = (game_dir / "mods" / installed) if installed else None
                source_is_installed = bool(
                    source_path.suffix.lower() == ".psarc"
                    and installed_path
                    and source_path.resolve() == installed_path.resolve()
                )
                if installed:
                    if not source_is_installed:
                        try:
                            installed_path.unlink(missing_ok=True)
                        except OSError as exc:
                            last_error = f"Could not replace the enabled mod in the game folder: {exc}"
                            return False
                if not source_is_installed:
                    active[destination.name] = False
                    links.pop(destination.name, None)
                    (data_dir / "activeMods.json").write_text(json.dumps(active, indent=4), encoding="utf-8")
                    (data_dir / "modLinks.json").write_text(json.dumps(links, indent=4), encoding="utf-8")

        with zipfile.ZipFile(temporary, "w", compression=zipfile.ZIP_DEFLATED) as output:
            if source_path.suffix.lower() == ".psarc":
                output.writestr(source_path.name, source_psarc_data)
            else:
                with zipfile.ZipFile(source_path, "r") as original:
                    for entry in original.infolist():
                        if entry.is_dir():
                            continue
                        base_name = Path(entry.filename).name.lower()
                        if base_name == "metadata.json" or base_name in ("image.png", "image.jpg", "image.jpeg", "image.webp"):
                            continue
                        output.writestr(entry, original.read(entry))
            output.writestr("metadata.json", json.dumps(metadata, indent=4, ensure_ascii=False))
            if image_bytes:
                suffix = str(image_suffix or ".png").lower()
                if suffix not in (".png", ".jpg", ".jpeg", ".webp"):
                    suffix = ".png"
                output.writestr(f"image{suffix}", image_bytes)
        os.replace(temporary, destination)
        should_delete_source = getSetting("deleteSourceOnImport", False) if delete_source is None else bool(delete_source)
        if should_delete_source and source_path.resolve() != destination.resolve():
            source_path.unlink(missing_ok=True)
        return True
    except (OSError, zipfile.BadZipFile, RuntimeError) as exc:
        temporary.unlink(missing_ok=True)
        last_error = f"Could not save this mod to the library: {exc}"
        return False


def deleteMod(mod_name):
    """Remove a mod from disk, active state, and every saved profile."""
    global last_error
    last_error = ""
    source = mods_dir / str(mod_name)
    active_path, links_path = data_dir / "activeMods.json", data_dir / "modLinks.json"
    active = _read_json(active_path, {})
    links = _read_json(links_path, {})
    installed = links.get(str(mod_name))
    if installed and (not game_dir or not isValidGameDir()):
        last_error = "The game folder is unavailable, so the installed PSARC cannot be removed safely."
        return False
    if installed and game_dir:
        try:
            (game_dir / "mods" / installed).unlink(missing_ok=True)
        except OSError as exc:
            last_error = f"Could not remove the enabled PSARC from the game folder: {exc}"
            return False
    try:
        source.unlink(missing_ok=True)
    except OSError as exc:
        last_error = f"Could not remove the mod from the library: {exc}"
        if installed:
            active[str(mod_name)] = False
            links.pop(str(mod_name), None)
            active_path.write_text(json.dumps(active, indent=4), encoding="utf-8")
            links_path.write_text(json.dumps(links, indent=4), encoding="utf-8")
        return False
    active.pop(str(mod_name), None)
    links.pop(str(mod_name), None)
    active_path.write_text(json.dumps(active, indent=4), encoding="utf-8")
    links_path.write_text(json.dumps(links, indent=4), encoding="utf-8")
    for preset_file in presets_dir.glob("*/activeMods.json"):
        profile = _read_json(preset_file, {})
        if str(mod_name) in profile:
            profile.pop(str(mod_name), None)
            preset_file.write_text(json.dumps(profile, indent=4), encoding="utf-8")
    shutil.rmtree(temp_dir / "metadata" / source.stem, ignore_errors=True)
    return True


def setGameDir(selectedPath):
    global game_dir
    if not selectedPath:
        return False
    candidate = Path(selectedPath).expanduser().resolve()
    if not (candidate / "tlou-ii.exe").is_file():
        return False
    game_dir = candidate
    table = handleData()
    table["game_dir"] = str(candidate)
    saveData(table)
    initialize()
    return True


def initialize():
    global game_dir, temp_dir
    _ensure_directories()
    table = handleData()
    saved = table.get("game_dir", "")
    game_dir = Path(saved).expanduser() if saved else None
    if not isValidGameDir():
        game_dir = None
        print("Game directory is not set or is invalid.")
        return False
    temp_dir = data_dir / "temp"
    temp_dir.mkdir(parents=True, exist_ok=True)
    handleActiveMods()
    print("Initialized.")
    return True


def cleanup():
    if getSetting("disableModsOnExit", False):
        disableAllMods()
    if temp_dir and temp_dir.exists():
        shutil.rmtree(temp_dir, ignore_errors=True)


def getLastError():
    return last_error


atexit.register(cleanup)
