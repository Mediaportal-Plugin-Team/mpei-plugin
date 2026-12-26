## MPEI Plugin aka Extensions

> **Fork note (1.39 rebuild):** This branch is adapted to the new extension server
> of team-mediaportal.com and to MediaPortal 1.39 (x64, AnyCPU).
> Details, test results and known limits: [docs/REBUILD-1.39.md](docs/REBUILD-1.39.md).
> Ready-made package: `Setup/Extensions-1.6.0.7.mpe1` (built with `MPEMaker.exe`).
> Since 1.6.0.3, installed extensions also show the repository values
> (hits, rating, compatibility, badges) through a name index.

## MediaPortal 1.39 package (1.6.1.0)

The MediaPortal 1.39 package is `dist/Extensions-1.6.1.0.mpe1`, built with
`python tools/build_mpe1.py --config packaging/mpe1.json --output dist/Extensions-1.6.1.0.mpe1`.
Since 1.6.1.0 it ships only the plugin payload (MPEIPlugin.dll, MPEIHelper.exe,
extension_settings.xml, the MPEI language files) and the stock Extensions settings
trees under `%Config%\Extensions\Skin` (Default, DefaultWide, DefaultWideHD). It
installs no `%Skin%` entries: the maintained MediaPortal 1.39 skins own their
Extensions layouts (`myextensions2.xml`, `myextensions2info.xml`,
`myextensions2settings.xml`, `myextensions2slideshow.xml`).

[![MP AnyCPU](https://img.shields.io/badge/MP-AnyCPU-blue?logo=windows&logoColor=white)](https://github.com/Mediaportal-Plugin-Team/mpei-plugin/releases)
[![GitHub Workflow Status](https://img.shields.io/github/actions/workflow/status/Mediaportal-Plugin-Team/mpei-plugin/build.yml?logo=github)](https://github.com/Mediaportal-Plugin-Team/mpei-plugin/actions)
[![GitHub](https://img.shields.io/github/license/Mediaportal-Plugin-Team/mpei-plugin?color=blue)](https://github.com/Mediaportal-Plugin-Team/mpei-plugin/blob/master/LICENSE)
[![GitHub release (latest SemVer including pre-releases)](https://img.shields.io/github/v/release/Mediaportal-Plugin-Team/mpei-plugin?include_prereleases)](https://github.com/Mediaportal-Plugin-Team/mpei-plugin/releases)
[![GitHub release (latest by date including pre-releases)](https://img.shields.io/github/downloads-pre/Mediaportal-Plugin-Team/mpei-plugin/latest/total?label=release@downloads)](https://github.com/Mediaportal-Plugin-Team/mpei-plugin/releases)
[![StandWithUkraine](https://raw.githubusercontent.com/vshymanskyy/StandWithUkraine/main/badges/StandWithUkraine.svg)](https://github.com/vshymanskyy/StandWithUkraine/blob/main/docs/README.md)

The Extensions plugin for MediaPortal allows you to browse, install, update and uninstall plugin/skin extensions all from the GUI.

Plugins can even create a GUI for their settings so users don't need to enter configuration to update popular settings.

<!-- final-verification-screenshots -->
## Screenshots

Curated fullscreen screenshots from the MediaPortal 1.39 end-to-end verification (MPEIPlugin, x64, 1920x1080, seeded test data):

| Skin | View | Screenshot |
| --- | --- | --- |
| Apollo | Interaction state | ![MPEIPlugin - Apollo - Interaction state](docs/screenshots/x64-Apollo-interact-02.png) |
| Apollo | Main window | ![MPEIPlugin - Apollo - Main window](docs/screenshots/x64-Apollo-main-01.png) |
| Ares | Interaction state | ![MPEIPlugin - Ares - Interaction state](docs/screenshots/x64-Ares-interact-02.png) |
| Ares | Main window | ![MPEIPlugin - Ares - Main window](docs/screenshots/x64-Ares-main-01.png) |
