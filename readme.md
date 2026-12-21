# Universal Translator

An NVDA add-on that translates text **offline and online**: local neural machine translation models work without an internet connection, and public services (Google Translate, Yandex Translate, Microsoft Translator) can be used when online.

## Features

- Open the translation layer with a single shortcut (`NVDA+shift+t`); every command runs from the layer.
- Translate the selected text, the clipboard, the last phrase NVDA spoke, or the text of the focused control (layer keys `T`, `Shift+T`, `S` and `A`).
- Swap the source and target languages (layer key `Y`).
- Open the add-on settings (layer key `O`).
- Toggle automatic translation (layer key `K`).
- Toggle online translation (layer key `I`).
- Translate the focused application automatically.
- Copies the translation to the clipboard by default.
- Works completely offline once the models are downloaded; online translation is optional.
- Downloads the required model automatically the first time it is needed, unless automatic downloading is switched off.
- Choose the offline provider and download its models from the add-on settings.

### Layered shortcuts

To avoid clashes with other add-ons, **all commands run through the translation
layer**. The only direct shortcut opens the layer:

| Command | Shortcut |
| ------- | -------- |
| Open the translation layer | `NVDA+shift+t` or `NVDA+alt+t` |

While the layer is active (5 seconds), press a single command key:

| Command | Layer key |
| ------- | --------- |
| Translate the selected text | `T` |
| Translate the clipboard | `Shift+T` |
| Translate the last phrase NVDA spoke | `S` |
| Swap the languages | `Y` |
| Translate the focused control | `A` |
| Open the settings | `O` |
| Toggle automatic translation | `K` |
| Toggle online translation | `I` |
| Cancel the layer | `Escape` |

You can rebind the layer shortcut in NVDA's input gestures dialog.

## Supported languages

**Source language** and **Target language** drop-downs list every language
supported by the online translation services (Google Translate, Yandex
Translate and Microsoft Translator), so every user can translate into and out
of their own language. When **Use online translation** is enabled, almost any
language pair can be translated.

The **Source language** drop-down also offers **Detect language automatically**.
With Google Translate or Microsoft Translator selected, the online service
detects any language it supports itself. Offline, and with Yandex Translate,
the add-on's own detector is used, which recognises Turkish and English. The
target language cannot be automatic.

The offline models cover nearly every language in the add-on:

| Source | Target | Models |
| ------ | ------ | ------ |
| Turkish | English | dedicated `tr-en` model (≈150 MB; TC-Big ≈450 MB) |
| English | Turkish | dedicated `en-tr` model (≈450 MB) |
| Most other supported pairs | | small multilingual OPUS-MT models, through English (≈80 MB each) |
| Languages that OPUS-MT does not contain | | multilingual NLLB-200 model (≈600 MB) |

The dedicated Turkish/English models give the best quality. Every other pair
that both multilingual OPUS-MT models contain is translated through English:
the text is first translated into English and then into the target language.
The NLLB-200 model covers the remaining languages, such as Korean, Malay,
Filipino, and most Indian and African languages.

A few languages have no offline model at all (Dogri, Divehi, Hmong, and
Kriol). Corsican, Konkani, and Hawaiian can be translated *into* English
offline, but not from English. For those directions, enable **Use online
translation** or choose another language. If a pair has no offline model and
online translation is disabled, the add-on says so instead of failing
silently.

The multilingual NLLB-200 model is published under the CC BY-NC 4.0 licence
and is downloaded separately on demand; it is not part of the add-on package.

## Offline providers and model downloads

The add-on can use two offline providers. Both run entirely on your computer
with CTranslate2 and SentencePiece:

- **OPUS-MT (standard)** is the default. Turkish to English uses the small,
  fast model; English to Turkish uses the TC-Big model.
- **OPUS-MT TC-Big (high quality)** uses the larger TC-Big model for Turkish
  to English as well. English to Turkish uses the same file as the standard
  provider, so it is never downloaded twice.

The provider choice only affects the Turkish/English pair. Every other pair
uses the shared multilingual OPUS-MT or NLLB-200 models, whichever covers it.

Open **NVDA menu → Preferences → Settings → Universal Translator** and use the
**Models** section to choose the provider and download the models for the
selected language pair. The status next to the **Download models** button
shows whether the models are already installed; a pair that is translated
through English needs both multilingual models.

**Download missing translation models automatically** controls the automatic
download only. When it is switched off, automatic translation waits until the
model is installed instead of downloading it; translating selected text, the
clipboard or the focused control, and the **Download models** button, still
download a missing model.

## Getting started

1. **Install the add-on.** Double click the `offlineTranslator-<version>.nvda-addon`
   file, then restart NVDA.

2. **Translate.** Select some text, press `NVDA+shift+t` to open the layer and
   then press `T`.

   The first offline translation downloads the model for the selected language
   pair (roughly 150 MB for Turkish to English, 450 MB for English to Turkish,
   and about 80 MB for each multilingual OPUS-MT model) into the NVDA user
   configuration directory. This only needs an internet connection once;
   afterwards everything happens offline. The models for any pair can also be
   downloaded in advance with the **Download models** button.

3. **Configure.** Source and target languages, the offline provider, model
   downloads, the model directory and the clipboard option can be changed in
   **NVDA menu → Preferences → Settings → Universal Translator**.

   The add-on registers its own category in NVDA's settings dialog, exactly as
   described in the NVDA Add-on Development Guide. You can also open the
   settings from the layer (`NVDA+shift+t`, then `O`).

### Automatic translation

If you use an application in a language you do not understand, enable
**Automatically translate the text of the focused control** in the
add-on settings. The language of the focused control is detected from its text
and translated into the target language, which is then spoken.

This works even when the application and the operating system use a different
locale, because the language is detected from the text itself.

You can also translate a single control without switching anything on: open
the layer (`NVDA+shift+t`) and press `A`.

If **Download missing translation models automatically** is switched off,
automatic translation does not download a model by itself. Install the model
once from the **Models** section of the add-on settings, then automatic
translation starts working immediately.

### Translating the last spoken phrase

Sometimes the text you want to translate is exactly what NVDA has just read,
and selecting it again would move the focus or interrupt your work. The add-on
records the last phrase NVDA spoke. Open the layer (`NVDA+shift+t`) and press
`S`; the captured phrase is translated and announced like any other
translation.

The language is detected from the phrase itself. If the phrase is too short to
detect reliably (a single button label, for example), the source language from
the add-on settings is used. If the phrase is already in the target language,
the add-on says so instead of translating it.

The **Translates the last phrase NVDA spoke** command can also be assigned to
a direct gesture in **NVDA menu → Preferences → Input Gestures → Universal
Translator**.

### Model directory

By default the models are stored in
`%APPDATA%\nvda\offlineTranslatorModels`. Each provider keeps its models in
its own sub-directory. Use the **Browse...** button in the
add-on settings to store them somewhere else, for example on another drive.

## Development setup

```sh
# 1. Install the tooling and runtime dependencies
py -3.13 -m pip install -r requirements.txt

# 2. Bundle the runtime dependencies into the add-on directory
py -3.13 tools\copy_runtime_deps.py

# 3. Download the models for local testing (optional)
py -3.13 tools\download_models.py

# 4. Build the add-on
py -3.13 -m SCons
```

The resulting `.nvda-addon` package is created in the project root. It
contains the add-on code, the bundled `ctranslate2` and `sentencepiece`
packages, the documentation and the translations. The translation models are
**not** bundled; they are downloaded on first use.

`tools\download_models.py` stores models under `addon/models` for local
testing. At runtime the add-on uses the directory configured in its settings,
which defaults to `%APPDATA%\nvda\offlineTranslatorModels`; set the model
directory to `addon/models` when testing from source.

### Testing

```sh
py -3.13 tools\test_translation.py
py -3.13 tools\test_last_spoken.py
py -3.13 tools\test_auto_translate.py
py -3.13 tools\test_online_translate.py
py -3.13 tools\test_model_downloader.py
py -3.13 tools\test_addon_bundle.py
```

`test_translation.py` runs a translation outside NVDA using the bundled
dependencies and verifies that the models produce sensible output.
`test_last_spoken.py` checks the last-spoken recorder, `test_auto_translate.py`
the language detector and the automatic translation controller,
`test_online_translate.py` the response parsing of the online providers, and
`test_model_downloader.py` model integrity, download retries and the provider
registry without touching the network. `test_addon_bundle.py` extracts the
built `.nvda-addon` package and runs the add-on against it; build the package
first (see above).

### Regenerating the translation template

```sh
py -3.13 -m SCons pot
```

This writes `offlineTranslator.pot`. Add the new strings to
`addon/locale/<lang>/LC_MESSAGES/nvda.po` afterwards.

## Online translation

When online translation is enabled (layer command `I`), every translation request
goes to the selected online provider. The provider is chosen in the add-on
settings (**NVDA menu -> Preferences -> Settings -> Universal Translator**):

- Google Translate
- Yandex Translate
- Microsoft Translator

If an online request fails (for instance because the internet connection is
down), the local offline model is used automatically when it is installed.
Toggle online translation off again (layer command `I`) to always use the
local models.

### Privacy

Offline translation never sends your text anywhere; the models run entirely on
your computer.

Online translation sends the text you translate to the selected provider
(Google Translate, Yandex Translate or Microsoft Translator). These are public
web endpoints rather than official APIs, so they may change or be unavailable
at any time.

**Important:** if **Automatically translate the text of the focused control**
and online translation are both enabled, the text of every control that
receives focus is sent to the selected online service automatically. This can
include notes, documents and e-mail messages. Password fields are always
excluded. If you work with sensitive text, keep online translation off and use
the local models.

## About

Universal Translator lets a blind or low-vision NVDA user understand applications written in a language they do not know. Offline translation needs no internet connection after the initial model download, and online translation can be enabled whenever a connection is available.

The add-on runs neural machine translation (OPUS-MT checkpoints converted to [CTranslate2](https://opennmt.net/CTranslate2/)) entirely on the computer's CPU, so no text ever leaves the machine. Tokenization is done locally with [SentencePiece](https://github.com/google/sentencepiece).

You can translate selected text, the clipboard, the last phrase NVDA spoke or the focused control on demand, or let the add-on automatically detect and translate window texts while you browse — announced in your target language with NVDA's own speech.

## Developer

Universal Translator is developed by **YUSUF GOKOGLAN**.

- E-mail: [gkoglanyusuf@gmail.com](mailto:gkoglanyusuf@gmail.com)
- Source code: [GitHub repository](https://github.com/YUSUF-GOKOGLAN/NVDA-Translation-Addon)

Feedback, bug reports and feature requests are welcome by e-mail.

## Requirements

- NVDA 2026.1 or later (tested with 2026.3.1). The bundled libraries are
  compiled for the Python 3.13 that NVDA 2026.1 and later embed, so older
  NVDA releases (2024.1 - 2025.x, Python 3.11) cannot load the add-on.
- A 64-bit Windows system.
- Python 3.13 for development only. End users do not need Python; the add-on
  bundles every library it needs.

## How it works

The models are [OPUS-MT](https://huggingface.co/Helsinki-NLP) checkpoints
pre-converted to the
[CTranslate2](https://opennmt.net/CTranslate2/) format, which gives fast
CPU-only inference. Tokenization uses
[SentencePiece](https://github.com/google/sentencepiece) directly, so the
add-on does not depend on the much larger `transformers` package.

## License

GPL v2 or later. See `COPYING.txt`.
