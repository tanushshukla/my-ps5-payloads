# My PS5 Payloads

A small, automatically updated JSON source for [PS5 Payload Manager](https://github.com/itsPLK/ps5-payload-manager).

## Add the source to your PS5

Open **Payload Manager → Settings → Manage Sources → Add Source** and paste:

```text
https://raw.githubusercontent.com/tanushshukla/my-ps5-payloads/main/payloads.json
```

## Included payloads (79 ELF entries)

All download links in [payloads.json](payloads.json) point directly to official third-party GitHub releases, with SHA-256 checksums. No ELF binaries are mirrored here.

### Original collection

- [Prospero Manager](https://github.com/notmaj0r/ProsperoMgr) — `ProsperoMgr.elf`
- [Orbit Store](https://github.com/saawant12/orbit-store-ps5) — `orbit_store.elf`
- [BlackBox](https://github.com/D3ATHLY/blackbox) — `blackbox.elf` (**Developer explicitly warns against launching the ELF with Payload Manager. Install its FFPKG with ShadowMount instead.**)
- [HyperHEN](https://github.com/Michele-M-Media/HYPERHEN) — versioned ELF; **check firmware compatibility carefully**
- [RESTORE_PM](https://github.com/KINGDKAK/RESTORE_PM) — `RESTORE_PM.elf`

### Additional releases missing from PS5 Payloads Atlas

- [LiveShell Engine](https://github.com/ZiZc3/LiveShell) — `liveshell.elf`; PS5 animated backgrounds
- [Kura Loader](https://github.com/NookieAI/kura) — `kura-loader-ps5.elf`; PS5 companion toolset
- [YetAnotherControllerEnabler](https://github.com/MegaCadeDev/YetAnotherControllerEnabler) — `YetAnotherControllerEnabler.elf`
- [Snes9x PS5](https://github.com/MisterTemaki/snes9xPS5) — versioned `Snes9xPS5-v*.elf`; installer/helper for its home-screen app
- [PS5 LAN Transfer](https://github.com/Uss15/ps5-lan-transfer) — `ps5-lan-transfer.elf`
- [PS5 Unified Autoloader](https://github.com/itsPLK/ps5-unified-autoloader) — versioned `ps5-unified-autoloader-v*.elf`; **startup-chain tool, not ordinary manual-launch payload**
- [PKG Sender Receiver](https://github.com/Loopayeh/pkg-sender) — `pkg-receiver.elf`; works with companion desktop app
- [PS5SX2 Installer](https://github.com/Swordpdf/PS5SX2) — `PS5SX2Installer.elf`; PS2 emulator installer
- [PS5SX2 Helper](https://github.com/Swordpdf/PS5SX2) — `PS5SXHelper.elf`; companion PS2 emulator helper
- [SwanStationPS5 Disc Daemon](https://github.com/darkxex/SwanStationPS5) — `SwanStationPS5-DiscDaemon.elf`; helper for external PS1 disc drive
- [Ruffle Flash PS5 Helper](https://github.com/ZiZc3/Ruffle-Flash-PS5) — `helper.elf`; companion emulator app required
- [PS5X360 AutoLog (Preview)](https://github.com/BrinooTk/PS5X360) — `PS5X360-AutoLog-v*.elf`; preview logging helper, not the main Xbox 360 emulator
- [PS5 Unified Autoloader X](https://github.com/bsk193/ps5-unified-autoloader-x) — versioned `ps5-unified-autoloader-x-v*.elf`; alternative startup-chain tool
- [Prospero Menu](https://github.com/StonedModder/Prospero-Menu) — `ProsperoMenu.elf`; PS5 ShellUI overlay menu, install after kstuff/ShadowMount (tested on FW 13.60)
- [Puckbridge PS5](https://github.com/ThisIsAkill/PuckbridgePS5) — `ghost-control-ps5.elf`; Ghostcontrol-derived controller tool with gyro and motion support for Steam Controller (2026), firmware 13.60 tested
- [RommPS](https://github.com/s0liton/RommPS) — `romm-sync.elf`; PS5 background RomM server game/save syncing payload (requires compatible HEN and RomM server)
- [PSCloud](https://github.com/bc160201983/ps5-cloud-save) — `pscloud-dashboard.elf`; cloud-save dashboard companion ELF
- [PS5 Linux Loader](https://github.com/soniciso1/ps5-linux-loader) — `ps5-linux-loader.elf`; Linux boot loader for supported PS5 firmware, with **experimental** 13.60/PS5 Pro support. Requires Linux media and upstream setup instructions. Kernel packages from [ps5-linux-patches](https://github.com/ps5-linux/ps5-linux-patches) are not ELF payloads and are not included.
- [PS5 NZB Downloader](https://github.com/lchmagKekse/PS5-NZB-Downloader) — `ps5_nzb_downloader_v*.elf`; experimental prerelease NZB/Usenet downloader with web UI on port 4202; requires a Usenet provider and jailbroken PS5. Only download content you are authorized to access.
- [PS4Mount](https://github.com/gasb07/ps4mount) — `ps4mount.elf`; run PS4 fake PKGs from exFAT USB on a jailbroken PS5. v0.8.0 keeps packages in their original folders and makes kernel logging optional. **Experimental: database corruption/rebuild prompts remain possible. Never enter rest mode while PS4Mount is running; system software corruption may require a reinstall that erases all console data. Disable automatic rest mode, back up saves and stop PS4Mount before rest mode. Web panel has no password; trusted LAN only.**
- [ezRemote Server](https://github.com/cy33hc/ps5-ezremote-server) — `ezremote-server.elf`; PS5 background payload for the separate [ezRemote Client](https://github.com/cy33hc/ps5-ezremote-client) homebrew app, enabling remote package installations. ezRemote Client can auto-start the server; avoid launching duplicate instances.
- [RecompStore](https://github.com/elripalda/RecompStore) — `RecompStore-Installer.elf`; installs the separate PS5 Recomp Store home-screen app from the official signed/checksummed release. Requires kstuff, an ELF loader and ShadowMountPlus 1.7 Beta 5 or newer.
- [PS5 Game Updater](https://theghostonline.dev/theghostonline/PS5-Game-Updater) — `game-updater.elf`; experimental game update engine with web UI on port 7920 and optional community backports. **Forgejo-hosted, not automatically tracked by the GitHub-only updater. SHA-256 calculated from a user-provided ELF; not independently matched to publisher metadata.**
- [ps5-smbd](https://github.com/Marice/ps5-smbd) — `ps5-smbd.elf`; SMB2/3 server sharing PS5 `/data` and `/mnt` read/write over the LAN. **Security warning:** documented fixed login `ps5`/`ps5`; anyone with network access and these credentials can alter or delete files. Use only on a trusted, isolated network; never expose port 445 to the internet.
- [Kraken Mount](https://github.com/quer3q/kraken-mount) — `kraken-mount.elf`; **experimental beta** PS5 game mounter for plaintext debug FPKGs and plain/zstd/LZ4 game folders. Requires an ELF loader; bundles ampr-emu-ng, registers home-screen tiles, and offers a web UI on port 8097. Back up data before testing.
- [ShadowKraken](https://github.com/MNeroba/ShadowKraken) — `ShadowKraken.elf`; **experimental development prerelease** with library management, disk-image mounting and native debug FPKG support. Requires kstuff-lite v1.07+ and an ELF loader. **Native FPKG mounting/launch is not yet verified on a PS5.** Web API on port 10101 has **no authentication**: trusted LAN only. Back up files and saves before testing.
- [PS5 Cleanup](https://github.com/xXBneutzerNameXx/PS5-Cleanup) — `ps5cleanup_v1.0.10.elf`; cleanup utility for jailbroken PS5 consoles. **Destructive operation warning:** starts in non-deleting test mode, but disabling test mode and confirming can permanently delete games, apps, saves and other data. Back up important files, verify selections, and protect jailbreak entry points. Developer-tested on PS5 Pro firmware 12.00; other configurations not verified. Upstream warns against Safe Mode **Rebuild Database** because it can remove installed PS4 fake-PKG games.
- [PS5 Trophy Info](https://github.com/Zubastic/PS5-Trophy-Info) — `trophy-info.elf`; experimental trophy browser/editor with backup and restore, web UI on port 5911, and optional fake profile engine. **Back up trophy data; trophy edits and live system-process patches can cause corruption or instability.**
- [PS5 Trophy Info Auto](https://github.com/Zubastic/PS5-Trophy-Info) — `trophy-info-auto.elf`; experimental headless autoload engine for fake trophy profiles; logs on port 5919. **Patches live system UI memory; use cautiously.**
- [TITAN CORE](https://github.com/devchmod/TITAN-CORE) — `TITAN-CORE-v1.0.elf`; PS5 debug-FPKG mounting, USB/extended-drive installer, diagnostics and web UI on port 8097. **Bundles kstuff-lite 1.11 and ShadowMountPlus 1.7beta10: disable separate autoload entries for those services before launching.** Requires jailbreak/ELF loader; v1.0 has not had a new PS5 hardware compatibility playtest, and in-app update/restart is not yet hardware verified. Back up important data; retail/encrypted PKGs are unsupported.
- [Disk Space Analyzer for PS5](https://github.com/igorwojda/ps5-disk-space-alalizer) — `disk-space-analyzer.elf`; beta utility to scan internal, M.2 and USB storage, inspect game/folder sizes and preview selective cleanup. Requires an ELF loader; Media tile and local web UI on port 8833. **Back up important data and review selections: cleanup can permanently delete files.**
- [AniketosHEN](https://git.etawen.dev/Alex0/AniketosHEN/) — `AniketosHEN.elf`, v0.04v; system-level homebrew enabler. **Verify firmware compatibility and avoid conflicting resident HEN services.** Checksum calculated from a supplied ELF; upstream binary and release date not independently verified. Manually tracked (self-hosted release server).
- [VI-Patch](https://github.com/ZiZc3/VI-Patch) — `vi-patch.elf`; game-specific GTA VI patch payload for `PPSA38500`, game versions `01.002.001` and `01.002.002`; optional FPS, weather, graphics, FOV and ultrawide changes. Load before starting the game; 60 FPS and Weather fix are on by default. **Do not combine the ELF with VI-Patch XML or conflicting game patches.** Some options are experimental, mutually exclusive, or require forced 120 Hz output.
- [ps5debug-NG](https://github.com/Pharaoh2k/ps5debug-NG) — versioned `ps5debug-NG_v*.elf`; advanced TCP debugger for jailbroken PS5 with process/kernel memory access, scans, breakpoints and ELF injection. Supports explicitly recognised firmware versions 3.xx–13.60; check [upstream support table](https://github.com/Pharaoh2k/ps5debug-NG#supported-firmwares). **Danger: writing process/kernel memory can crash games or the console or corrupt data. Limit debug connections to a trusted isolated LAN and back up important data.**

**Payload Manager catalog entries are not safety endorsements.** Some ELFs install or support separate home-screen applications, some are experimental, and others are only appropriate as jailbreak bootstrap components. Read upstream instructions and verify console/firmware compatibility.


### GTA VI performance and frame generation

- [Swordpdf LSFG 60](https://github.com/Swordpdf/ps5-mvfg/releases) — `lsfg60.elf`; PS5 Pro 30 to 60 FPS; SDR only; requires own Lossless.dll 3.2.2.0.
- [Swordpdf MVFG 120](https://github.com/Swordpdf/ps5-mvfg/releases) — `mvfg120.elf`; PS5 Pro 40 to 120 FPS; HDR supported; requires 40 FPS patch, 120 Hz and own Lossless.dll.
- [Swordpdf MVFG Base PS5](https://github.com/Swordpdf/ps5-mvfg/releases) — `baseps5.elf`; Base PS5 frame generation; requires GPU memory patch, 40 FPS patch, 120 Hz and own Lossless.dll; 13.60 unsupported.
- [GTA VI FPS Unlocker](https://github.com/HSgod/ps5-fpsunlocker-gta6/releases) — `GTAVI.UnlockFPS_v1.18.elf`; Native FPS unlock for base PS5 and Pro; check game build and firmware; increased load and experimental options.
- [LPZ Framegen](https://github.com/Lilpez/LPZ-Framegen/releases) — `lpz_framegen.elf`; Base PS5 GTA VI frame generation; do not combine with FPS unlockers; HDR frame generation unsupported.

**Compatibility and safety:** Swordpdf v0.2 documents PS5 Pro 13.00 (tested), 11.60 (flicker and FPS drops), and base PS5 11.40 (with the memory patch); base 13.60 is unsupported. The required legally obtained DLL goes in `/data/ps5-lsfg/Lossless.dll`. Game fingerprint checks may reject incompatible backports; consult upstream for PSSR-off requirements. Avoid rest mode; closing the game can cause suspend timeout. HSgod and LPZ are game-build-specific; do not assume firmware or backport compatibility. Do not stack frame-generation or FPS-unlock payloads. Back up saves and read upstream documentation before launching.

### Kstuff-ng (Beta)

- [EchoStretch Kstuff-ng v1.00](https://github.com/EchoStretch/kstuff-ng/releases/tag/v1.00) — `kstuff.elf`. Upstream claims firmware 1.00–13.60, including new FPKG support on 12.00–13.60. GitHub marks this as a regular release, but the developer labels it Beta. Experimental system-level jailbreak component; verify firmware, loader and bootstrap compatibility, back up saves, and do not load alongside another Kstuff implementation or a bundle containing Kstuff. Not an ordinary application payload. Automatic updates follow official non-prerelease GitHub releases; these may still be developer-labelled beta builds.

### Haul (Public beta)

- [Haul](https://github.com/Dang3rZone/Haul) — `haul.elf`; game and file manager across internal, M.2, extended and USB storage. **Back up important data before moving files; moving loader-registered games can affect launchability.**

### OnionHEN-NG (Stable Hotfix 4)

- [OnionHEN-NG](https://github.com/kadorna1/onionHEN-NG/releases/tag/1.0.0-h4) — `OnionHEN.elf`; integrated PS5 HEN/Toolbox and embedded kstuff-ng v1.04. Upstream kstuff-ng claims firmware 1.00–13.60, but a compatible kernel exploit and ELF loader are still required. **Load only `OnionHEN.elf` for normal startup; release assets `elfldr-ps5.elf` and `kstuff.elf` are optional fallbacks, not extra payloads to stack. Do not run alongside etaHEN, CheatRunner, PHU Tools, YonCore or Kylin Core.** Plugin API v0.0.3 is required for plugins; verify firmware and back up saves before system-level modifications.

### PSWloader (Windows 11 UEFI boot payload)

- [PSWloader](https://github.com/mr-Native/PSWloader/releases/tag/v1.3.2) — `PSWloader.elf`; stable v1.3.2 payload boots native Windows 11 on compatible PS5 Fat, Slim or Pro via custom UEFI. **The ELF alone is not an installer:** a matching `pswloader-v*-Install-Files.zip`, official Windows 11 ISO, and separate M.2 SSD or USB target are required. Windows 11 **Pro, Enterprise or Education** is required (not Home); console needs compatible jailbreak/Payload Manager. **Back up files: upgrading from v1.2 or earlier to v1.3 requires reinstalling Windows; never delete the tiny PS5 GameOS reserved partitions.** Avoid running while kstuff or etaHEN is active. Stable releases are tracked automatically; newer prereleases are excluded.

### PS5 Home Assistant (MQTT)

- [PS5 Home Assistant](https://github.com/Marice/ps5-homeassistant/releases/tag/v0.3.0) — `ps5-homeassistant.elf`; v0.3.0 Home Assistant MQTT discovery, PS5 temperatures, FPS, game, power, storage and live trophy/download/game/storage events, TV notifications, plus optional game/payload launch and rest-mode/power-off controls. **Requires an MQTT broker and ps5-exporter v0.3.0+ for telemetry; ps5-signal is optional for lights/beeps. No TLS to the broker: keep MQTT on a trusted isolated LAN with a dedicated account/password.** Power controls are off by default; power-off ends the jailbreak and Home Assistant cannot wake a sleeping jailbroken PS5. Upstream has tested one PS5 Pro on firmware 13.60; other versions are unverified.

### Network game libraries and SMB/NFS shares

- [Blackwire SMB](https://github.com/XXD3V3L0P3RXX/BlackwireSMB/releases/tag/v0.3.0-beta.3) — `Blackwire.elf`; **prerelease v0.3.0-beta.3** for preparing supported PS5 games hosted on PC SMB shares, with local startup files, compressed-image support, and browser interface on port 5918. Requires active jailbreak/Kstuff, ShadowMountPlus, ELF loader and a trusted PC SMB share. **Only firmware 13.00-family has been tested; gameplay and Media shortcut opening are not confirmed for this exact release, and previous unexpected shutdowns remain unexplained.** Keep original PC files/backups, complete ongoing operations and stop the old resident before replacing it; only load one Blackwire process at once. The updater follows official prereleases because no stable release exists.
- [PS5 Network Mounting](https://github.com/sweenyxsky-oss/PS5-Network-Mounting/releases/tag/v2.1.0) — `PS5NetworkMounting-v2.1.0.elf`; **stable v2.1.0**, read-only SMB2/3 and NFS shares exposed at `/hostapp` **inside this payload's process only**. **Not a kernel or system-wide filesystem mount**: PS5 games, home screen and other homebrew cannot access the share directly. Web control panel/API defaults to port 18080 on all network interfaces; keep it on a trusted LAN and protect share credentials. The updater follows stable releases and accepts either versioned or unversioned official ELF filenames.

### PatchDL

- [PatchDL](https://github.com/knutwurst/ps5-patchdl) — `patchdl_0.3.15.elf`; official PS4/PS5 game updates, firmware-aware patch selection, resumable downloads and downgrades. Claimed firmware 1.00–13.60; tested on 11.60 and 13.60. **Back up saves before downgrading; newer saves may not load on older versions. Game replacement can remove an installed game before reinstalling.** Disc and PlayStation Store games only; trusted LAN web UI on port 12880.

### GTA VI mods, trainers and controller support (December 2026)

All entries below are **official GitHub release ELF assets**. In most cases they require GTA VI **PPSA38500, game version 01.002.001**, a jailbroken PS5 and an ELF loader. **Do not launch multiple mod menus, camera hookers, custom-radio payloads or frame-generation mods simultaneously** unless their authors explicitly document compatibility. Back up saves before experimenting. Listing does not mean we independently console-tested an ELF.

- [GTA VI Real Car Names](https://github.com/haki6661/gta6-carnames) — `gta6-carnames.elf`: replaces fictional car names in English and German. **Early and only partially tested on FW 9.60.** Same release also includes `gta6-carnames-undo.elf` (revert changes) and `gta6-carnames-probe.elf` (read-only checks).
- [GTA VI Blinkers](https://github.com/haki6661/gta6-blinker) — `gta6-blinker.elf`: turn signals follow GPS navigation, firmware 9.60 tested.
- [GTA VI Flying Cars](https://github.com/gabeparra/gta6-flying-cars) — `gta6-flying-cars.elf`: RIPAZHA-style flying-car handling in offline free roam.
- [GTA VI Weather Fix](https://github.com/lowbit/ps5-gta6-weather) — `gta6weather.elf`: repairs stuck seasons and weather.
- [GTA VI Water Sun Fix](https://github.com/Diner0l/GTA6-Water-Sun-Fix) — `watersun.elf`: avoids over-bright sun reflection in overcast weather.
- [Vice Mod Menu](https://github.com/Kuroosh/vice-mod-menu-ps5) — `Vice_Mod_Menu.elf`: vehicle spawner, cheats and weather/time controls; tested FW 12.20 and 13.60.
- [GrandTheftMenu](https://github.com/APOTHEKKER/GrandTheftMenu) — `GTM_Loader.elf` (with bundled ViceTuner) **or** `GTM.elf` (menu only): **choose only one**; offline Story Mode.
- [GTA VI Mouse/Keyboard Mod](https://github.com/PhialsBasement/gta6-mnk-mod) — `ps5repl.elf`: PS5 memory bridge; requires the project's companion Linux/chiaki-ng setup.
- [Amalgam Frame Generation](https://github.com/amithm3/amalgam) — `amalgam.elf`: **requires a private `lossless.pack` generated from an owned copy of Lossless Scaling**. Do not stack with other frame-generation payloads.
- [GTA VI Web Menu](https://github.com/firmanjml/gta6-web-menu/releases/tag/v0.3.1) — `gta6-web-menu-0.3.1.elf`: phone/browser GTA VI **story-mode-only** trainer for `PPSA38500` game `01.002.001` on compatible jailbroken PS5. Requires ps5debug-NG first and ELF loader port 9021; web UI on port 8744. **v0.3.1 was reported working on PS5 FW 10.60; the newer v0.4.0 is an untested prerelease and is not tracked by the stable updater.** Back up saves before using game-altering features, stay offline, and avoid simultaneous overlapping trainer/patch ELFs. The web page and ps5debug are accessible on the LAN without authentication: trusted isolated network only; never port-forward to the internet.
- [GTA VI Spotify Radio](https://github.com/NEKOSAIKO/GTA6-Spotify-Radio) — `vi-spotify.elf`: **requires VI-Patch v1.9.5+ and a Windows companion application**.
- [CompletionistVI](https://github.com/bigFloofster/completionistVI) — versioned `CompletionistVI-PS5-*.elf`: read-only story completion tracker; requires ps5debug; tested on one FW 13.60 console.
- [Vice Suite](https://github.com/voidgrain/vice-suite) — `ViceSuiteAutoLoader.elf`: auto-attaching story-mode menu. Requires separate kstuff/etaHEN and ps5debug setup; tested FW 13.40.
- [GTA VI Raw Aim and Gyro](https://github.com/soldsawn/ps5-gta6-rawaim) — `ps5-gta6-gyro.elf` (DualSense direct gyro aiming and steering) and `ps5-kbm-bridge-rawaim.elf` (keyboard/mouse bridge).
- [GTA6-FM](https://github.com/mastersword64/GTA6-FM) — `gta6fm.elf`: custom internet/local radio. Avoid simultaneous Custom Radio controllers without documented compatibility.
- [FruitBasket](https://github.com/hadobedo/FruitBasket) — `FruitBasket.elf`: third-party app manager inside GTA VI's iFruit phone.
- [GTA VI Web Trainer](https://github.com/deFIATer/GTA6-PS5-Web-Trainer) — `GTA6WebTrainer.elf`: offline trainer; requires compatible ps5debug-NG.
- [PS5 Control Hub](https://github.com/coru182/PS5-Control-Hub) — versioned `ps5-control-hub-v*.elf`: PS5 controller/keyboard/mouse support with GTA VI raw aiming and mixed per-firmware testing.
- [WheelSupport](https://github.com/Shadow1363/WheelSupport) — `wheelpad.elf`: presents a Logitech G29 racing wheel as a virtual DualSense to PS5 games.

### Leonida Enhanced Edition (GTA VI patches)

- [Leonida Enhanced Edition v3.2.0](https://github.com/lowbit/leonida-enhanced-edition/releases/tag/v3.2.0) — `leonida-ee.elf`; GTA VI game patches for versions `01.003.001` and `01.002.001`, with 60/40 FPS and 120 Hz options, weather/rain fixes, custom radio, camera controls, first-person sights, extra map markers and other quality-of-life options. **Version 3.2.0 was primarily tested on `PPSA38500`, base PS5 firmware 13.00. New v3.2.0 options are not tested on 01.002.001, and firmware/title coverage varies; protected PS Store copies on firmware 14 are unsupported.** Load **after kstuff and before starting GTA VI**, and close/restart the game when updating. **Remove other GTA VI patch payloads from autoload: only one GTA VI patch payload should run, except the specifically documented OpenLeonidaMenu companion.** Back up saves; some settings persist in saves and Uncensored-related items can be lost if loaded without the patch. Stable GitHub releases are checked automatically.

### ViceTuner and ViceFX (GTA VI performance and visuals)

- [ViceTuner v2.4.4](https://github.com/HSgod/ViceTuner/releases/tag/v2.4.4) — `ViceTuner_v2.4.4.elf`; GTA VI FPS/graphics tuner, browser control panel on port 6160, 30/40/60 FPS controls and live render settings in retail XOM Data-Only mode. **Frame generation, VRR LFC, 120 Hz, ultrawide and FOV require Full Mode with a compatible decrypted game/FSELF and kstuff-ng or ElKerninoStuff.** Developer reports firmware 14.40/14.42 improvements. Experimental in-memory modifications; verify your firmware and GTA VI title/version, back up saves and limit the web UI to a trusted LAN.
- [ViceFX v1.1.2](https://github.com/windystrife/ps5-vicefx/releases/tag/v1.1.2) — `ps5-vicefx-1.1.2.elf`; resident GTA VI frame generation, visual effects, trainer and VI-Patch file integration. Supports `01.003.001` (`PPSA38500`/`PPSA01547`) and `01.002.001` (`PPSA38500`). Requires active kstuff and ELF loader port 9021. **Lens pack is a separate ZIP; LSFG requires an independently obtained `Lossless.dll` version 3.2.2.0 or 3.3, not 4.0.** Physical testing of this exact ELF is limited; a firmware 14.10 frame-generation crash and unexplained console shutdowns have been reported. Back up saves and close GTA VI when updating. Stable releases are tracked; newer test prereleases are excluded.

**Avoid stacking independent GTA VI FPS unlock, frame-generation and visual-patch ELFs (including Leonida, ViceTuner and ViceFX) without explicit compatibility confirmation from the developers.** Overlapping patches can destabilize the game or console; test one configuration at a time.

### PS5 DB Restore

[PS5 DB Restore](https://github.com/Maleficent-Fee-6131/ps5-db-restore) (`ps5_db_restore.elf`) restores missing home screen entries after a database rebuild. **It writes to both game databases on launch.** Keep the backups under `/data/ps5upload/dbcopy/`. The developer verified M.2 fPKG recovery on firmware 14.42. In v0.1.0, folder and exFAT image recovery remains untested on hardware. Launching those titles requires ShadowMount+ or equivalent.

## Automatic updates

[GitHub Actions](.github/workflows/update-payloads.yml) checks the latest stable releases for **the tracked upstream projects** every hour (at minute 23 UTC). When a release changes, [update_payloads.py](update_payloads.py) updates `payloads.json`:

- release tag/version;
- ELF download URL and filename;
- release date;
- SHA-256 checksum (from the GitHub release asset digest, or calculated from the binary if needed).

An update is only committed when the manifest changes. If GitHub is unavailable or a checksum cannot be determined, the job fails without publishing partial changes. If a new upstream release does not include an expected companion ELF, that entry is left unchanged while other projects can still update. Each run checks for duplicate filenames to prevent Payload Manager install collisions.

### Run the check immediately

1. Open the [Actions tab](https://github.com/tanushshukla/my-ps5-payloads/actions).
2. Select **Update PS5 payload releases**.
3. Choose **Run workflow** → **Run workflow** on `main`.

If an update job cannot push changes due to permissions, check **Settings → Actions → General → Workflow permissions** and allow read/write access to the `GITHUB_TOKEN` for this repository.

GitHub scheduled runs may be delayed and can be disabled after long inactivity on public repositories. Re-enable the workflow in **Actions** if GitHub pauses it.

**Note:** Updating the JSON does *not* install or run an update on your PS5. Refresh the catalog in Payload Manager and update installed payloads there. Only download and run homebrew you trust.
