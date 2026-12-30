#!/usr/bin/env python3
"""Refresh official PS5 ELF release metadata in payloads.json.

Upstream binaries are never mirrored or committed here.
Each catalog entry is explicitly tied to one trusted GitHub repository and
one expected ELF filename pattern; releases without that asset are skipped.
"""

import hashlib
import json
import os
import re
import sys
import urllib.request
import urllib.error
from pathlib import Path

CATALOG = Path(__file__).with_name("payloads.json")
SOURCES = {
    "prosperomgr": ("notmaj0r/ProsperoMgr", r"ProsperoMgr\.elf"),
    "orbit-store": ("saawant12/orbit-store-ps5", r"orbit_store\.elf"),
    "blackbox": ("D3ATHLY/blackbox", r"blackbox\.elf"),
    "hyperhen": ("Michele-M-Media/HYPERHEN", r"HyperHEN[-_]v\d+(?:[._]\d+)+\.elf"),
    "ps5-db-restore": ("Maleficent-Fee-6131/ps5-db-restore", r"ps5_db_restore\.elf"),
    "restore_pm": ("KINGDKAK/RESTORE_PM", r"RESTORE_PM\.elf"),
    "liveshell": ("ZiZc3/LiveShell", r"liveshell\.elf"),
    "kura-loader": ("NookieAI/kura", r"kura-loader-ps5\.elf"),
    "controller-enabler": ("MegaCadeDev/YetAnotherControllerEnabler", r"YetAnotherControllerEnabler\.elf"),
    "snes9x-ps5": ("MisterTemaki/snes9xPS5", r"Snes9xPS5[-_]v[\da-z._-]+\.elf"),
    "ps5-lan-transfer": ("Uss15/ps5-lan-transfer", r"ps5-lan-transfer\.elf"),
    "unified-autoloader": ("itsPLK/ps5-unified-autoloader", r"ps5-unified-autoloader-v[\da-z._-]+\.elf"),
    "pkg-receiver": ("Loopayeh/pkg-sender", r"pkg-receiver\.elf"),
    "ps5sx2-installer": ("Swordpdf/PS5SX2", r"PS5SX2Installer\.elf"),
    "ps5sx2-helper": ("Swordpdf/PS5SX2", r"PS5SXHelper\.elf"),
    "swanstation-disc-daemon": ("darkxex/SwanStationPS5", r"SwanStationPS5-DiscDaemon\.elf"),
    "ruffle-flash-helper": ("ZiZc3/Ruffle-Flash-PS5", r"helper\.elf"),
    "ps5x360-autolog": ("BrinooTk/PS5X360", r"PS5X360-AutoLog-[\da-z._-]+\.elf"),
    "unified-autoloader-x": ("bsk193/ps5-unified-autoloader-x", r"ps5-unified-autoloader-x-v[\da-z._-]+\.elf"),
    "prospero-menu": ("StonedModder/Prospero-Menu", r"ProsperoMenu\.elf"),
    "puckbridge-ps5": ("ThisIsAkill/PuckbridgePS5", r"ghost-control-ps5\.elf"),
    "romm-sync": ("s0liton/RommPS", r"romm-sync\.elf"),
    "ps5-linux-loader": ("soniciso1/ps5-linux-loader", r"ps5-linux-loader\.elf"),
    "ps5-nzb-downloader": ("lchmagKekse/PS5-NZB-Downloader", r"ps5_nzb_downloader_v[\da-z._-]+\.elf"),
    "ps4mount": ("gasb07/ps4mount", r"ps4mount\.elf"),
    "ezremote-server": ("cy33hc/ps5-ezremote-server", r"ezremote-server\.elf"),
    "recompstore-installer": ("elripalda/RecompStore", r"RecompStore-Installer\.elf"),
    "ps5-smbd": ("Marice/ps5-smbd", r"ps5-smbd\.elf"),
    "kraken-mount": ("quer3q/kraken-mount", r"kraken-mount\.elf"),
    "shadowkraken": ("MNeroba/ShadowKraken", r"ShadowKraken\.elf"),
    "ps5-cleanup": ("xXBneutzerNameXx/PS5-Cleanup", r"ps5cleanup_v[\da-z._-]+\.elf"),
    "ps5-trophy-info": ("Zubastic/PS5-Trophy-Info", r"trophy-info\.elf"),
    "ps5-trophy-info-auto": ("Zubastic/PS5-Trophy-Info", r"trophy-info-auto\.elf"),
    "titan-core": ("devchmod/TITAN-CORE", r"TITAN-CORE-v[\da-z._-]+\.elf"),
    "disk-space-analyzer": ("igorwojda/ps5-disk-space-alalizer", r"disk-space-analyzer\.elf"),
    "vi-patch": ("ZiZc3/VI-Patch", r"vi-patch\.elf"),
    "ps5debug-ng": ("Pharaoh2k/ps5debug-NG", r"ps5debug-NG_v[\da-z._-]+\.elf"),
    "mvfg-lsfg60": ("Swordpdf/ps5-mvfg", r"lsfg60\.elf"),
    "mvfg120": ("Swordpdf/ps5-mvfg", r"mvfg120\.elf"),
    "mvfg-baseps5": ("Swordpdf/ps5-mvfg", r"baseps5\.elf"),
    "gtavi-unlockfps": ("HSgod/ps5-fpsunlocker-gta6", r"GTAVI\.UnlockFPS_v\d+(?:\.\d+)+\.elf"),
    "lpz-framegen": ("Lilpez/LPZ-Framegen", r"lpz_framegen\.elf"),
    "kstuff-ng": ("EchoStretch/kstuff-ng", r"kstuff\.elf"),
    "haul": ("Dang3rZone/Haul", r"haul\.elf"),
    "ps5-patchdl": ("knutwurst/ps5-patchdl", r"patchdl_[\da-z._-]+\.elf"),
    "onionhen-ng": ("kadorna1/onionHEN-NG", r"OnionHEN\.elf"),
    "pswloader": ("mr-Native/PSWloader", r"PSWloader\.elf"),
    "ps5-homeassistant": ("Marice/ps5-homeassistant", r"ps5-homeassistant\.elf"),
    "leonida-ee": ("lowbit/leonida-enhanced-edition", r"leonida-ee\.elf"),
    "vicetuner": ("HSgod/ViceTuner", r"ViceTuner_v[\da-z._-]+\.elf"),
    "ps5-vicefx": ("windystrife/ps5-vicefx", r"ps5-vicefx-[\da-z._-]+\.elf"),
    "blackwire-smb": ("XXD3V3L0P3RXX/BlackwireSMB", r"Blackwire\.elf"),
    "ps5-network-mounting": ("sweenyxsky-oss/PS5-Network-Mounting", r"PS5NetworkMounting(?:-v[\da-z._-]+)?\.elf"),
    "gta6-carnames": ("haki6661/gta6-carnames", r"gta6-carnames\.elf"),
    "gta6-carnames-undo": ("haki6661/gta6-carnames", r"gta6-carnames-undo\.elf"),
    "gta6-carnames-probe": ("haki6661/gta6-carnames", r"gta6-carnames-probe\.elf"),
    "gta6-blinker": ("haki6661/gta6-blinker", r"gta6-blinker\.elf"),
    "gta6-flying-cars": ("gabeparra/gta6-flying-cars", r"gta6-flying-cars\.elf"),
    "gta6-weather": ("lowbit/ps5-gta6-weather", r"gta6weather\.elf"),
    "gta6-water-sun": ("Diner0l/GTA6-Water-Sun-Fix", r"watersun\.elf"),
    "gta6-vice-menu": ("Kuroosh/vice-mod-menu-ps5", r"Vice_Mod_Menu\.elf"),
    "gta6-grandtheftmenu-loader": ("APOTHEKKER/GrandTheftMenu", r"GTM_Loader\.elf"),
    "gta6-grandtheftmenu": ("APOTHEKKER/GrandTheftMenu", r"GTM\.elf"),
    "gta6-mnk-repl": ("PhialsBasement/gta6-mnk-mod", r"ps5repl\.elf"),
    "gta6-amalgam": ("amithm3/amalgam", r"amalgam\.elf"),
    "gta6-web-menu": ("firmanjml/gta6-web-menu", r"gta6-web-menu-[\da-z._-]+\.elf"),
    "gta6-spotify-radio": ("NEKOSAIKO/GTA6-Spotify-Radio", r"vi-spotify\.elf"),
    "gta6-completionist": ("bigFloofster/completionistVI", r"CompletionistVI-PS5-v[\da-z._-]+\.elf"),
    "gta6-vice-suite-autoloader": ("voidgrain/vice-suite", r"ViceSuiteAutoLoader\.elf"),
    "gta6-direct-gyro": ("soldsawn/ps5-gta6-rawaim", r"ps5-gta6-gyro\.elf"),
    "gta6-direct-kbm": ("soldsawn/ps5-gta6-rawaim", r"ps5-kbm-bridge-rawaim\.elf"),
    "gta6-fm": ("mastersword64/GTA6-FM", r"gta6fm\.elf"),
    "gta6-fruitbasket": ("hadobedo/FruitBasket", r"FruitBasket\.elf"),
    "gta6-web-trainer": ("deFIATer/GTA6-PS5-Web-Trainer", r"GTA6WebTrainer\.elf"),
    "ps5-control-hub": ("coru182/PS5-Control-Hub", r"ps5-control-hub-v[\da-z._-]+\.elf"),
    "wheelpad": ("Shadow1363/WheelSupport", r"wheelpad\.elf"),
}
PS_CLOUD_REPOSITORY = "bc160201983/ps5-cloud-save"
PRERELEASE_SOURCES = {"ps5-nzb-downloader", "shadowkraken", "blackwire-smb"}
MAX_BINARY_SIZE = 512 * 1024 * 1024


def latest_release(repository, allow_prerelease=False):
    url = (f"https://api.github.com/repos/{repository}/releases?per_page=20"
           if allow_prerelease else
           f"https://api.github.com/repos/{repository}/releases/latest")
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "my-ps5-payloads-updater",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if os.environ.get("GH_TOKEN"):
        headers["Authorization"] = f"Bearer {os.environ['GH_TOKEN']}"
    request = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(request, timeout=30) as response:
        release = json.load(response)
    if allow_prerelease:
        release = next((item for item in release if not item.get("draft")), None)
        if release is None:
            raise ValueError(f"No published releases for {repository}")
    elif release.get("draft") or release.get("prerelease"):
        raise ValueError(f"Nonstable release returned for {repository}")
    if not release.get("tag_name"):
        raise ValueError(f"Missing release tag for {repository}")
    return release


def sha256_for_asset(asset):
    digest = asset.get("digest") or ""
    if re.fullmatch(r"sha256:[0-9a-fA-F]{64}", digest):
        return digest.split(":", 1)[1].lower()

    # GitHub sometimes omits asset digests; stream the binary to hash it.
    url = asset["browser_download_url"]
    request = urllib.request.Request(
        url, headers={"User-Agent": "my-ps5-payloads-updater"}
    )
    hasher = hashlib.sha256()
    count = 0
    with urllib.request.urlopen(request, timeout=90) as response:
        while chunk := response.read(1024 * 1024):
            count += len(chunk)
            if count > MAX_BINARY_SIZE:
                raise ValueError(f"Asset exceeds 512 MB limit: {url}")
            hasher.update(chunk)
    if not count:
        raise ValueError(f"Empty ELF download: {url}")
    return hasher.hexdigest()


def version_from_asset(ident, asset_name, tag):
    if ident == "hyperhen":
        match = re.fullmatch(
            r"HyperHEN[-_]v(\d+(?:[._]\d+)+)\.elf", asset_name, re.IGNORECASE
        )
        return "v" + match.group(1).replace("_", ".")
    return tag


def refresh(catalog):
    by_id = {}
    for item in catalog["payloads"]:
        ident = item["id"]
        if ident in by_id:
            raise ValueError(f"Duplicate payload id: {ident}")
        by_id[ident] = item

    if set(SOURCES) - set(by_id):
        raise ValueError(f"Missing manifest entries: {sorted(set(SOURCES) - set(by_id))}")

    # PS5SX2 supplies two distinct payloads from the same release.
    # Cache API results per upstream repository to reduce GitHub rate usage.
    releases = {}
    for ident, (repository, pattern) in SOURCES.items():
        release = releases.get(repository)
        if release is None:
            try:
                release = latest_release(repository, allow_prerelease=ident in PRERELEASE_SOURCES)
            except urllib.error.HTTPError as exc:
                if exc.code != 404:
                    raise
                print(
                    f"WARNING: {ident}: no latest stable release for "
                    f"{repository} (HTTP 404); keeping previous entry",
                    file=sys.stderr,
                )
                continue
            releases[repository] = release
        matches = [
            asset for asset in release.get("assets", [])
            if re.fullmatch(pattern, asset.get("name") or "", re.IGNORECASE)
        ]
        if len(matches) != 1:
            # A new upstream release may temporarily omit a companion helper.
            # Preserve its previous working link without blocking all updates.
            print(
                f"WARNING: {ident}: found {len(matches)} matching ELF assets "
                f"in {repository} release {release['tag_name']}; keeping previous entry",
                file=sys.stderr,
            )
            continue
        asset = matches[0]
        url = asset.get("browser_download_url", "")
        expected_prefix = f"https://github.com/{repository}/releases/download/"
        if not url.lower().startswith(expected_prefix.lower()):
            raise ValueError(f"Unexpected download URL for {ident}: {url}")
        filename = asset["name"]
        checksum = sha256_for_asset(asset)
        version = version_from_asset(ident, filename, release["tag_name"])
        item = by_id[ident]
        item.update(
            filename=filename,
            url=url,
            version=version,
            last_update=(release.get("published_at") or "")[:10],
            checksum=checksum,
        )
        print(f"{item['name']}: {version} ({filename})")

    # Include every official PSCloud ELF asset as its own catalog entry.
    release = releases.get(PS_CLOUD_REPOSITORY) or latest_release(PS_CLOUD_REPOSITORY)
    for asset in release.get("assets", []):
        filename = asset.get("name") or ""
        if not re.fullmatch(r"pscloud-[a-z0-9_-]+\.elf", filename, re.IGNORECASE):
            continue
        ident = filename[:-4].lower().replace("_", "-")
        url = asset.get("browser_download_url", "")
        prefix = f"https://github.com/{PS_CLOUD_REPOSITORY}/releases/download/"
        if not url.lower().startswith(prefix.lower()):
            raise ValueError(f"Unexpected PSCloud URL: {url}")
        checksum = sha256_for_asset(asset)
        item = by_id.get(ident)
        if item is None:
            role = ident.removeprefix("pscloud-").replace("-", " ").title()
            item = {
                "id": ident, "name": f"PSCloud {role}", "filename": filename,
                "url": url,
                "description": f"Official PSCloud {role.lower()} ELF; consult upstream documentation for usage.",
                "version": release["tag_name"],
                "last_update": (release.get("published_at") or "")[:10],
                "category": "Utilities & Tools", "checksum": checksum,
                "author": "bc160201983",
                "source": f"https://github.com/{PS_CLOUD_REPOSITORY}",
                "details_url": f"https://github.com/{PS_CLOUD_REPOSITORY}/releases",
            }
            catalog["payloads"].append(item)
            by_id[ident] = item
        else:
            item.update(filename=filename, url=url, version=release["tag_name"],
                        last_update=(release.get("published_at") or "")[:10],
                        checksum=checksum)
        print(f"{item['name']}: {release['tag_name']} ({filename})")

    filenames = [item["filename"].lower() for item in catalog["payloads"]]
    if len(filenames) != len(set(filenames)):
        raise ValueError("Filename collision across payloads; refusing to publish")
    return catalog


def main():
    original = CATALOG.read_text(encoding="utf-8")
    updated = refresh(json.loads(original))
    output = json.dumps(updated, indent=2, ensure_ascii=False) + "\n"
    if output != original:
        CATALOG.write_text(output, encoding="utf-8")
        print("payloads.json updated")
    else:
        print("Already up to date")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"Update failed; catalog left unchanged: {exc}", file=sys.stderr)
        sys.exit(1)
