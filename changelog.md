# Changelog

## 1.6.2 (2026-12-21)

- **New:** the source language drop-down now offers **Detect language
  automatically**. Google Translate and Microsoft Translator detect any
  supported language themselves; offline and with Yandex Translate the add-on's
  own detector recognises Turkish and English. The target language cannot be
  automatic.
- **Fixed:** single Turkish words written with Turkish diacritics ("Başlat",
  "Seç", "İşlem") are now detected in automatic and focused-control
  translation.
- **Fixed:** HTTP protocol errors in online translation are now reported as
  online translation errors, so the offline fallback can take over instead of
  the error escaping.
- **Fixed:** when online translation is enabled and automatic translation falls
  back to a local model that is not installed, the missing model is no longer
  loaded and no repetitive load errors are logged.

## 1.6.1 (2026-12-14)

- **Fixed:** the TC-Big Turkish-to-English model is now recognised as installed,
  so it is no longer downloaded again even though both TC-Big models have the
  same model file size.
- **Fixed:** long texts keep the language token in every chunk when the
  multilingual OPUS-MT or NLLB-200 models are used, so text after the first
  chunk is translated into the right language.
- **Fixed:** the result of an automatic translation is no longer spoken after
  automatic translation is switched off.
- **Fixed:** changing the language pair or the online/offline mode cancels a
  pending automatic translation, so a stale result cannot interrupt the new
  content.

## 1.6.0 (2026-12-10)

- **New:** offline translation now covers nearly every language offered by the
  add-on, not only Turkish and English. A pair without a dedicated model is
  translated through English with the small multilingual OPUS-MT models, and
  the languages those models do not contain (for example Korean, Malay,
  Filipino, and most Indian and African languages) use the multilingual
  NLLB-200 model.
- **New:** the models for any language pair can be downloaded manually from the
  add-on settings. Select the source and target language and press "Download
  models"; the status field shows whether the selected pair is installed.
- **New:** the settings panel downloads every model a pair needs (for example
  both pivot models) and reports a single result.
- **Fixed:** opening the translation layer now plays a short beep instead of
  speaking "Translation layer activated". The spoken announcement replaced the
  phrase NVDA had just read, which prevented "translate last spoken" from
  translating it.
- **Improved:** the offline model registry is pinned to immutable Hugging Face
  revisions and verifies file sizes and SHA-256 digests, so downloads stay
  reproducible. The NLLB-200 model uses a text vocabulary and its own
  SentencePiece tokenizer, both handled by the add-on.

## 1.5.0 (2026-12-08)

- **New:** the source and target language drop-downs now list every language
  supported by the online providers, so each user can choose their own
  language pair. Pairs without an offline model are translated online, and a
  clear message is announced when online translation is disabled.
- **New:** the translation engine cache is bounded to a few models, so switching
  between offline providers no longer keeps every model (up to 1 GB) in memory.
- **New:** long texts are translated in smaller batches, and automatic
  translation only reads the first 4000 characters of a focused control.
- **Fixed:** a model download started from the settings panel is no longer
  duplicated by a translation command; an already complete model is never
  downloaded again.
- **Fixed:** the model directory is no longer pinned to the default path on the
  first save, and automatic-download bookkeeping is reset when the settings
  change.
- **Fixed:** the settings dialog is opened through NVDA's own settings dialog
  and focuses an already open instance instead of failing silently.
- **Fixed:** a single strong word such as "preferences" or "kapat" is now
  detected, so automatic and focused-control translation works for controls
  whose only text is a one-word label.
- **Fixed:** when the local detector does not recognise the text, online
  translation can now use the provider's own language detection instead of
  falling back to the configured source language.
- **Fixed:** the "translate last spoken" command uses the same detection and
  online fallback, so a captured phrase in an unexpected language is no longer
  mistranslated as the configured source language.
- **Fixed:** the focused-control command falls back to the configured source
  language when the text is too short for reliable detection.
- **Fixed:** downloads recover from interrupted connections, clean up their
  temporary directory and check free disk space before starting.
- **Fixed:** truncated model files are detected by size and repaired.
- **Improved:** the language detector no longer classifies Turkish text that
  contains x, q or w as English, and its Turkish word list was extended.
- **Improved:** the add-on uses the name "Universal Translator" consistently.
- **Privacy:** when online translation and automatic translation are both
  enabled, the text of the focused control is sent to the selected public
  online service. This is now documented in the readme and in the settings.

## 1.4.0 (2026-11-27)

- **New:** translate the last phrase NVDA spoke. Open the layer
  (`NVDA+shift+t`) and press `S`, or assign a gesture to **Translates the last
  phrase NVDA spoke** in NVDA's Input Gestures dialog. The phrase is captured
  from NVDA's own speech, so it does not have to be selected first. Its
  language is detected from the text; when the phrase is too short for a
  reliable detection, the configured language pair is used.
- **Fixed:** an empty translation result is now reported with a message
  instead of leaving the user without feedback.
- **Fixed:** the settings panel no longer applies the last language or online
  provider when a drop-down has no selection (`wx.Choice` reports `-1`).
- **Fixed:** after a model download the panel refreshes the actual model status
  instead of always claiming that the selected model is installed, which was
  wrong when the selection changed during the download.
- **Fixed:** longer translations are no longer cut off by the decoder limit
  (`max_decoding_length` is now 512 for chunks capped at 200 source tokens).

## 1.3.0 (2026-11-18)

- **New:** the add-on settings have a **Models** section. It shows whether the
  model for the selected language pair is installed and offers a **Download
  models** button.
- **New:** automatic model downloading can be switched on or off with
  **Download missing translation models automatically**. When it is off,
  automatic translation never starts a download; manual translations and the
  settings button still download a missing model.
- **New:** the offline translation provider can be selected in the settings.
  **OPUS-MT (standard)** keeps the existing models, so no model has to be
  downloaded again. **OPUS-MT TC-Big (high quality)** adds a higher-quality
  Turkish-to-English model; the English-to-Turkish model is shared by both
  providers and is downloaded only once.
- **Fixed:** cached translation engines are reloaded after a model is
  installed, no matter whether the download was started by a translation
  command, by automatic translation or by the settings panel.

## 1.2.0 (2026-11-18)

- **Security:** model downloads are pinned to immutable Hugging Face revisions;
  every large file is verified against its pinned SHA-256 digest and size
  before it is installed, and interrupted downloads are retried safely.
- **Fixed:** automatic translation now starts the model download itself when
  the model is missing, instead of silently doing nothing. A failed download
  is not retried endlessly by focus changes.
- **Fixed:** the translation engine cache is invalidated when the model
  directory changes, so the new directory is actually used.
- **Fixed:** stale automatic translations are no longer announced after the
  focus has moved to another control.
- **Fixed:** the layer no longer overwrites an input capture function installed
  by NVDA or by another add-on, and it restores the previous state when it
  ends.
- **Fixed:** German text is no longer misdetected as Turkish or English.
- **Fixed:** editable fields are translated from their typed text, and
  password fields are never translated.
- **Fixed:** long texts are split into sentence-based chunks (line breaks are
  preserved), so nothing is truncated by the decoder limit.
- **Fixed:** the settings panel no longer shows a second, redundant
  focus-change option; the automatic translation option alone controls the
  feature. Choosing the same source and target language is now rejected with a
  clear warning.
- **Changed:** NVDA 2026.1 or later is required, because the bundled
  dependencies are compiled for CPython 3.13 (NVDA 2024.1–2025.x use Python
  3.11 and cannot load them). The Windows GitHub Actions build now verifies
  the extension ABI and the packaged bundle.

## 0.3.0 (2026-10-21)

- **Fixed:** the settings panel could be selected in NVDA's settings dialog but
  stayed empty. The panel used a `helper.border` attribute that does not
  exist on NVDA's `BoxSizerHelper`, which made `makeSettings` fail. The model
  directory is now selected with NVDA's `PathSelectionHelper`.
- **New:** automatic translation of the focused application. When it is
  enabled, the language of the focused control is detected and its text is
  translated into the target language. The language is detected from the text
  itself, so it works even when the application and the operating system use a
  different locale.
- **New:** a command that translates the text of the focused control
  (`NVDA+shift+a`).
- **New:** options to choose whether the translation is spoken and whether it
  is copied to the clipboard, and to translate automatically when the focus
  moves to another control.
- **New:** the source and target language can be chosen in the settings panel.
- The keyboard shortcuts are now layered: every command can be triggered both
  with the shift and with the alt variant, for example `NVDA+shift+t` and
  `NVDA+alt+t`.

## 0.2.0 (2026-10-21)

- The settings now appear in NVDA's own settings dialog
  (**Preferences → Settings → Offline Translator**). The panel is registered
  with `NVDASettingsDialog.categoryClasses` and removed again when the add-on
  is terminated, as documented in the NVDA Add-on Development Guide.
- Fixed the detection of selected text. The selection is now looked up on the
  caret object, the focus object and the navigator object, instead of only on
  the focus object.
- Added the command **Open settings** (`NVDA+shift+o`), which opens NVDA's
  settings dialog directly on the add-on's category.
- The add-on no longer depends on the `transformers` package; only
  `ctranslate2` and `sentencepiece` are required.
- The `ctranslate2` and `sentencepiece` packages are bundled with the add-on,
  so no separate Python installation is needed.
- Translation models are downloaded automatically the first time they are
  needed and are then used completely offline.
- English and Turkish user interface and documentation.

## 0.1.0 (2026-10-21)

- Initial development version.
- Added commands to translate the current selection (`NVDA+shift+t`) and the
  clipboard contents (`NVDA+shift+control+t`).
- Added a command to swap the source and target languages (`NVDA+shift+y`).
- Added a settings panel for the source/target language, the model directory
  and whether the translation is copied to the clipboard.
- Translation models are downloaded automatically the first time they are
  needed and are then used completely offline.
- Bundles the `ctranslate2` and `sentencepiece` runtime dependencies, so no
  separate Python installation is required.
- English and Turkish user interface and documentation.
