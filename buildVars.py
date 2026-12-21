# Build customizations for the Offline Translator add-on.
# Change this file instead of sconstruct or manifest files, whenever possible.

from site_scons.site_tools.NVDATool.typings import AddonInfo
from site_scons.site_tools.NVDATool.utils import _

# Add-on information variables
addon_info = AddonInfo(
	# add-on Name/identifier, internal for NVDA
	addon_name="offlineTranslator",
	# Add-on summary/title, usually the user visible name of the add-on
	# Translators: Summary/title for this add-on
	# to be shown on installation and add-on information found in add-on store
	addon_summary=_("Universal Translator"),
	# Add-on description
	# Translators: Long description to be shown for this add-on on add-on information from add-on store
	addon_description=_("""Universal Translator is an NVDA add-on that translates text both offline and online.

Offline translation runs local neural machine translation (CTranslate2 OPUS-MT) models entirely on your own computer, so nothing leaves the machine. Online translation uses public services such as Google Translate, Yandex Translate and Microsoft Translator and can be toggled with a single shortcut. When online translation is enabled, the text you translate is sent to the selected service; if automatic translation is also enabled, the text of the focused control is sent automatically.

Features:
- Translate the selected text, the clipboard, the last phrase NVDA spoke, or the text of the focused control.
- Layered shortcuts: press NVDA+shift+T, then a single command key (T, Shift+T, S, Y, A, O, K, I or Escape).
- Automatic translation: while you browse an application, text written in a foreign language is detected, translated into your target language and spoken automatically.
- Toggle automatic translation and online translation from the translation layer.
- Choose the online provider (Google Translate, Yandex Translate or Microsoft Translator) in the add-on settings.
- Choose the offline provider (OPUS-MT standard or OPUS-MT TC-Big high quality) and download its models from the add-on settings; automatic model downloads can be switched off.
- Choose any source and target language supported by the online providers. Nearly every language also works fully offline: the Turkish-English pair uses its dedicated high-quality models, other pairs are translated through English with the small multilingual OPUS-MT models, and the remaining languages use NLLB-200. Offline models are downloaded on demand from the add-on settings.

Requires NVDA 2026.1 or later (Python 3.13, 64-bit). The translation models are downloaded on demand."""),
	# version
	addon_version="1.6.2",
	# Brief changelog for this version
	# Translators: what's new content for the add-on version to be shown in the add-on store
	addon_changelog=_("""Fixes for automatic language detection, Turkish diacritics and the online fallback.
- New: the source language drop-down now offers "Detect language automatically".
- Fixed: single Turkish words written with Turkish diacritics (for example "Başlat", "Seç", "İşlem") are detected in automatic and focused-control translation.
- Fixed: HTTP protocol errors in online translation are reported as online translation errors, so the offline fallback can take over.
- Fixed: automatic translation no longer tries to load a missing local model when online translation fails."""),
	# Add-on author(s)
	addon_author="YUSUF GOKOGLAN <gkoglanyusuf@gmail.com>",
	# URL for the add-on documentation support
	addon_url="https://github.com/YUSUF-GOKOGLAN/NVDA-Translation-Addon",
	# URL for the add-on repository where the source code can be found
	addon_sourceURL="https://github.com/YUSUF-GOKOGLAN/NVDA-Translation-Addon",
	# Documentation file name
	addon_docFileName="readme.html",
	# Minimum NVDA version supported (e.g. "2019.3.0", minor version is optional)
	#
	# NVDA 2026.1 is the first release that runs Python 3.13; the bundled
	# ctranslate2 and sentencepiece extensions are compiled for CPython 3.13
	# (cp313) and cannot be loaded by the Python 3.11 of NVDA 2024.1-2025.x.
	addon_minimumNVDAVersion="2026.1.0",
	# Last NVDA version supported/tested (e.g. "2024.4.0", ideally more recent than minimum version)
	addon_lastTestedNVDAVersion="2026.3.1",
	# Add-on update channel (default is None, denoting stable releases,
	# and for development releases, use "dev".)
	# Do not change unless you know what you are doing!
	addon_updateChannel=None,
	# Add-on license such as GPL 2
	addon_license="GPL v2",
	# URL for the license document the ad-on is licensed under
	addon_licenseURL="https://www.gnu.org/licenses/old-licenses/gpl-2.0.html",
)

# Define the python files that are the sources of your add-on.
pythonSources: list[str] = ["addon/globalPlugins/offline_translator/*.py"]

# Files that contain strings for translation. Usually your python sources
i18nSources: list[str] = pythonSources + ["buildVars.py"]

# Files that will be ignored when building the nvda-addon file
# Paths are relative to the addon directory, not to the root directory of your addon sources.
# The translation models are large (~1 GB for all providers) and are not shipped
# inside the .nvda-addon package; they are downloaded separately with
# tools\download_models.py and are fetched on demand by the add-on itself.
excludedFiles: list[str] = [
	"models/*",
	"models/*/*",
	"models/*/*/*",
	"models/*/*/*/*",
	"models/*/*/*/*/*",
	"models/*/*/*/*/*/*",
	"__pycache__/*",
	"*/__pycache__/*",
]

# Base language for the NVDA add-on
baseLanguage: str = "en"

# Markdown extensions for add-on documentation
markdownExtensions: list[str] = []

# Custom braille translation tables
brailleTables: dict = {}

# Custom speech symbol dictionaries
symbolDictionaries: dict = {}

# Custom speech dictionaries
speechDictionaries: dict = {}
