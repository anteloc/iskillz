---
name: moonshine-voice
description: Moonshine Voice (pip install moonshine-voice, Python module moonshine_voice) is an open source, on-device speech toolkit for Python, JavaScript/WebAssembly, iOS, Android, desktop and C/C++. Covers speech-to-text and live captions (Transcriber, MicTranscriber, Stream, TranscriptEventListener), key-term and context biasing, text-to-speech and voice cloning (TextToSpeech, GraphemeToPhonemizer), voice agents (AgentFlow, Dialog), choosing and downloading models, adding the library to an app or building it from source, debugging, and the C API (moonshine_* functions and options). Use when a task mentions Moonshine or moonshine-voice, code imports moonshine_voice, or a project needs on-device speech recognition, speech synthesis or a voice assistant.
---

# Moonshine Voice

Moonshine Voice is an open source, on-device AI toolkit for real-time voice agents and applications. This file covers installing the library on any platform, a minimal working example per language and the main usage pattern. The topics listed below cover each task in depth.

## What it is

- **Runs on-device.** It is fast and private. You need no account, credit card, API key or GPU.
- **Built for live streaming.** Latency stays low because most of the work happens while the user is still talking.
- **Covers many tasks.** High-level APIs handle transcription (speech-to-text), text-to-speech, voice cloning, speaker identification (diarization), command recognition and [conversational agents](references/voice-agent.md).
- **Runs on many platforms.** The same library runs on Python, JavaScript/WebAssembly, iOS, Android, macOS, Linux, Windows and Raspberry Pi. It also runs on IoT devices, microcontrollers, DSPs and wearables (see [micro](https://github.com/moonshine-ai/moonshine/blob/main/micro/README.md)).
- **Languages:**
  - **Speech-to-text:** English, Spanish, German, Mandarin, Japanese, Korean, Vietnamese, Tagalog, Ukrainian, Arabic.
  - **Text-to-speech:** English, Spanish, Arabic, German, French, Hindi, Italian, Japanese, Korean, Dutch, Portuguese, Russian, Turkish, Ukrainian, Vietnamese, Mandarin.
- **Models:** sizes range from tiny 1MB models for constrained devices up to models that beat Whisper Large V3 in accuracy. To choose one, see [model-selection](references/model-selection.md).

Live support: [Discord](https://discord.gg/27qp9zSRXF).

## Install

| Platform | Install |
|---|---|
| Python | `pip install moonshine-voice` |
| JavaScript (Node) | `npm install @moonshine-ai/moonshine-wasm` |
| JavaScript (web) | Import from `https://cdn.jsdelivr.net/npm/@moonshine-ai/moonshine-wasm/dist/index.js` |
| iOS / macOS | Add `https://github.com/moonshine-ai/moonshine-swift/` as a Swift package dependency in Xcode |
| Android | Add `ai.moonshine:moonshine-voice:0.1.6` to `build.gradle.kts` (Maven Central) |
| Linux | Prebuilt shared libraries for x86_64 and arm64 (see the C++ quickstart below) |
| Windows | Self-contained Visual Studio sample archive (see below) |
| Raspberry Pi | `sudo pip install --break-system-packages moonshine-voice` (USB microphone needed) |

For full project integration, CMake builds or new platforms, see [app-integration](references/app-integration.md).

## The core usage pattern

The API takes care of capturing and transcribing live speech. It gives you a high-level API built around events you can act on, and it works the same way in every language:

1. **Create** a transcriber. Use `MicTranscriber` for live microphone input, or `Transcriber` for audio you supply.
2. **Register listeners** for transcript events:
   - `onText` gets the in-progress text of the current line.
   - `onLine` gets each completed line, as an object with `.text` and other fields.
3. **Load** the model with `load()`. On first use this downloads the model files.
4. **Start** listening with `start()`.

Method names follow each language's conventions. JavaScript, Swift and Java use `onText`/`onLine`, `modelArch(...)` and `lastTranscriptionLatencyMs`. Python uses snake_case names such as `add_audio` and `transcribe_without_streaming`. For the full event flow (line started, updated, text changed, completed), `Stream` and `TranscriptEventListener`, see [transcription](references/transcription.md).

## Quickstart per language

### Python

```bash
pip install moonshine-voice
moonshine-voice mic --language en
```

This listens to the microphone and prints transcript updates as they arrive.

```bash
moonshine-voice agent
```

This runs a spoken wifi-setup conversation. It waits for a trigger phrase, asks questions and confirms the answers. Matching is semantic, so different natural wordings are recognized.

```bash
moonshine-voice tts --language en_us --text "Hello world"
```

This synthesizes the text and speaks it.

More: the [Getting Started Colab notebook](https://bit.ly/moonshine-colab) and a [video](https://www.youtube.com/watch?v=WH-AGvHmtoM).

### JavaScript (browser / Node)

```js
import { MicTranscriber, ModelArch } from 'https://cdn.jsdelivr.net/npm/@moonshine-ai/moonshine-wasm/dist/index.js';
 
const mic = new MicTranscriber()
  .modelArch(ModelArch.MediumStreaming)
  .onText((text) => showInProgress(text))
  .onLine((line) => appendLine(line.text, line.lastTranscriptionLatencyMs));
 
await mic.load();
await mic.start();
```

`showInProgress` and `appendLine` are your own UI functions.

### iOS and macOS (Swift)

The code is the same on both platforms:

```swift
import MoonshineVoice
 
let mic = MicTranscriber()
    .onText { [weak self] text in
        Task { @MainActor in self?.liveText = text }
    }
    .onLine { [weak self] line in
        Task { @MainActor in self?.lines.append(line.text) }
    }
 
try await mic.load()
try mic.start()
```

### Android (Java)

```java
import ai.moonshine.voice.MicTranscriber;
 
mic = new MicTranscriber(this)
        .onText(text -> transcriptText.setText(finishedLines + text))
        .onLine(line -> {
            finishedLines.append(line.text).append('\n');
            transcriptText.setText(finishedLines.toString());
        });
 
worker.execute(() -> {
    mic.load();
    mic.start();
});
```

Call `load()` and `start()` off the UI thread, as shown with `worker`.

### Linux (C++)

The portable C++ example downloads the library, an English speech-to-text model and a sample recording, then builds and runs a transcriber:

```bash
curl -O -L https://github.com/moonshine-ai/moonshine/releases/latest/download/cpp-examples.tar.gz
tar xzf cpp-examples.tar.gz
cd c++
./download-library.sh
g++ transcriber.cpp -Imoonshine-voice/include -Lmoonshine-voice/lib -lmoonshine -Wl,-rpath,'$ORIGIN/moonshine-voice/lib' -o transcriber
./transcriber
```

### Windows

1. Download [windows-cli-transcriber.tar.gz](https://github.com/moonshine-ai/moonshine/releases/latest/download/windows-cli-transcriber.tar.gz) and extract it.
2. Open `cli-transcriber\cli-transcriber.vcxproj` in Visual Studio.
3. Press Ctrl+Shift+B or F7 to build. The archive already contains the library and the model.

### Raspberry Pi

```bash
sudo pip install --break-system-packages moonshine-voice
moonshine-voice mic --language en
```

The pip package is optimized for the Pi.

- **Without `--break-system-packages`:** the [my-dalek README](https://github.com/moonshine-ai/moonshine/blob/main/examples/raspberry-pi/my-dalek/README.md) explains how to install into a virtual environment.
- **Screencast:** [YouTube](https://www.youtube.com/watch?v=NNcqx1wFxl0).

## Model downloads

The samples do not include model weights. Each engine downloads what it needs from `https://download.moonshine.ai/` on first use:

| Engine | Downloads |
|---|---|
| `Transcriber` | The speech model |
| `TextToSpeech` | Voice and G2P assets |
| `AgentFlow` | All of the above plus the embedding model |

- **Progress:** reported through the `onProgress` callback.
- **Cache:** files are cached under `filesDir` on Android and `Caches/MoonshineModels` on Apple platforms, so later launches work offline.
- **Voices:** switching to a different voice downloads whatever that voice needs, the same way.
- **Fully offline builds:** fetch the assets ahead of time and point the engine at them with `modelsFrom(path)`.

For cache locations, manifests and bundling, see [model-downloads](references/model-downloads.md).

## Example apps

Live browser demos are at [moonshine.ai](https://moonshine.ai/). Downloadable archives are on [GitHub Releases](https://github.com/moonshine-ai/moonshine/releases/latest) and are mostly named `{platform}-{Project}.tar.gz`.

| Platform | Examples | How to run |
|---|---|---|
| JavaScript | [stt](https://github.com/moonshine-ai/moonshine/releases/latest/download/web-stt.tar.gz), [tts](https://github.com/moonshine-ai/moonshine/releases/latest/download/web-tts.tar.gz) (with voice cloning), [agent-flow](https://github.com/moonshine-ai/moonshine/releases/latest/download/web-agent-flow.tar.gz), [dictation](https://github.com/moonshine-ai/moonshine/releases/latest/download/web-dictation.tar.gz), [meeting-notes](https://github.com/moonshine-ai/moonshine/releases/latest/download/web-meeting-notes.tar.gz) | Extract, run `node serve.mjs`, open http://localhost:8080/ |
| Python ([`examples/python/`](https://github.com/moonshine-ai/moonshine/blob/main/examples/python/)) | [basic_transcription.py](https://github.com/moonshine-ai/moonshine/blob/main/examples/python/basic_transcription.py) (WAV file, offline or streaming), [mic_transcription.py](https://github.com/moonshine-ai/moonshine/blob/main/examples/python/mic_transcription.py), [text_to_speech.py](https://github.com/moonshine-ai/moonshine/blob/main/examples/python/text_to_speech.py), [agent_flow.py](https://github.com/moonshine-ai/moonshine/blob/main/examples/python/agent_flow.py), [ollama_voice.py](https://github.com/moonshine-ai/moonshine/blob/main/examples/python/ollama-voice/ollama_voice.py) (mic → local [Ollama](https://ollama.com/) LLM), [finetune](https://github.com/moonshine-ai/moonshine/blob/main/examples/python/finetune/) | `pip install moonshine-voice` first. Finetune needs `pip install 'moonshine-voice[finetune]'` (see [domain-customization](references/domain-customization.md)) |
| iOS | [Transcriber](https://github.com/moonshine-ai/moonshine/releases/latest/download/ios-Transcriber.tar.gz), [TextToSpeech](https://github.com/moonshine-ai/moonshine/releases/latest/download/ios-TextToSpeech.tar.gz), [AgentFlow](https://github.com/moonshine-ai/moonshine/releases/latest/download/ios-AgentFlow.tar.gz) | Open the `.xcodeproj` (for example `Transcriber/Transcriber.xcodeproj`) |
| Android | [Transcriber](https://github.com/moonshine-ai/moonshine/releases/latest/download/android-Transcriber.tar.gz), [TextToSpeech](https://github.com/moonshine-ai/moonshine/releases/latest/download/android-TextToSpeech.tar.gz), [AgentFlow](https://github.com/moonshine-ai/moonshine/releases/latest/download/android-AgentFlow.tar.gz) | Open the extracted folder in Android Studio |
| macOS | [BasicTranscription](https://github.com/moonshine-ai/moonshine/releases/latest/download/macos-BasicTranscription.tar.gz), [MicTranscription](https://github.com/moonshine-ai/moonshine/releases/latest/download/macos-MicTranscription.tar.gz), [TextToSpeech](https://github.com/moonshine-ai/moonshine/releases/latest/download/macos-TextToSpeech.tar.gz), [AgentFlow](https://github.com/moonshine-ai/moonshine/releases/latest/download/macos-AgentFlow.tar.gz) (has a `--text` mode) | Open the Xcode project, or build with SwiftPM where noted |
| Linux | [cpp-examples.tar.gz](https://github.com/moonshine-ai/moonshine/releases/latest/download/cpp-examples.tar.gz), [transcriber.cpp](https://github.com/moonshine-ai/moonshine/blob/main/examples/c++/transcriber.cpp), [text-to-speech.cpp](https://github.com/moonshine-ai/moonshine/blob/main/examples/c++/text-to-speech.cpp) | Use `download-library.sh`, then build with g++ |
| Windows | [cli-transcriber](https://github.com/moonshine-ai/moonshine/releases/latest/download/windows-cli-transcriber.tar.gz) (WAV file or live mic) | Visual Studio, F7 |
| Raspberry Pi | [my-dalek](https://github.com/moonshine-ai/moonshine/releases/latest/download/raspberry-pi-my-dalek.tar.gz), [Pi Help Bot](https://github.com/moonshine-ai/pi-help-bot) | Install the pip package; a USB mic is recommended |

## Topics

Each topic is a guide in `references/`. Open the one that matches the task; the verbatim docs it draws on are listed under it.

- [transcription](references/transcription.md): Speech-to-text from files or the microphone, streaming audio in, and handling transcript events.
  Docs: [using/transcription.md](references/docs/using-transcription.md)
- [domain-customization](references/domain-customization.md): When transcripts get jargon, names or acronyms wrong: key terms, context biasing, measuring the gain, fine-tuning.
  Docs: [models/domain-customization.md](references/docs/models-domain-customization.md)
- [voice-agent](references/voice-agent.md): Spoken dialogs, voice forms and assistants with AgentFlow and Dialog: questions, confirmations, spelled input, streamed replies.
  Docs: [using/conversational-agent.md](references/docs/using-conversational-agent.md)
- [text-to-speech](references/text-to-speech.md): Speaking text, streaming LLM output to audio, choosing or cloning a voice, and grapheme-to-phoneme conversion.
  Docs: [using/text-to-speech.md](references/docs/using-text-to-speech.md)
- [model-selection](references/model-selection.md): Which model size or language to pick: available models, accuracy, speed benchmarks, quantization, HuggingFace.
  Docs: [models/index.md](references/docs/models-index.md), [models/available-models.md](references/docs/models-available-models.md), [models/accuracy.md](references/docs/models-accuracy.md), [using/benchmarks.md](references/docs/using-benchmarks.md), [models/quantization.md](references/docs/models-quantization.md), [models/huggingface.md](references/docs/models-huggingface.md)
- [model-downloads](references/model-downloads.md): Getting model files onto a device: automatic downloads, the cache directory, download manifests, offline bundling.
  Docs: [using/downloading-models.md](references/docs/using-downloading-models.md), [api/options.md](references/docs/api-options.md)
- [app-integration](references/app-integration.md): Adding the library to an iOS, Android, desktop or other app, building it with CMake, bindings and porting.
  Docs: [using/adding-the-library.md](references/docs/using-adding-the-library.md), [using/building-from-source.md](references/docs/using-building-from-source.md)
- [debugging](references/debugging.md): When output is missing or wrong: console logs, saving the input audio, logging API calls.
  Docs: [using/debugging.md](references/docs/using-debugging.md)
- [reference](references/reference.md): Exact signatures, options, defaults and C functions, rather than a how-to.

Topics under reference (read reference first):

- [classes](references/classes.md): The high-level classes of the language bindings: constructors, methods, events, properties.
  Docs: [api/classes.md](references/docs/api-classes.md)
- [options](references/options.md): Every option name, value and default, for each component.
  Docs: [api/options.md](references/docs/api-options.md)
- [c-api](references/c-api.md): The C API: constants, data structures, functions, and who owns and frees memory.
  Docs: [api/c-api.md](references/docs/api-c-api.md)

## Source docs

Verbatim copies that apply across topics:

- [index.md](references/docs/index.md)
- [quickstart.md](references/docs/quickstart.md)
- [using/index.md](references/docs/using-index.md)
- [examples.md](references/docs/examples.md)

Docs over 300 lines start with a generated contents list giving line numbers, so a section can be read on its own instead of the whole file.
