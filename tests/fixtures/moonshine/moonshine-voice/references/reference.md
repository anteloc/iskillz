# Moonshine Voice API Reference

Use this topic to look up exact API details for Moonshine Voice: class members, option names and values, constants, error codes, data structures and C functions. It does not explain concepts or walk through tasks. For installation, the quickstart and the main usage pattern (load a model, create a `Transcriber` or `MicTranscriber`, listen for transcript events), see the root skill `SKILL.md`.

The reference has three parts. Each sub-topic holds the full details for its part:

| Part | What it covers | Go to |
|---|---|---|
| Classes | The high-level classes in the language bindings, with their constructors, methods, events and properties | `references/classes.md` |
| Options | Option names and values passed as `moonshine_option_t` in C or as keyword options in a binding | `references/options.md` |
| C API | Constants, data structures, functions, and the rules for who owns and frees memory | `references/c-api.md` |

## Classes at a glance

Open `references/classes.md` for exact signatures. It covers these classes:

| Class | Area |
|---|---|
| `Transcriber` | Speech to text |
| `MicTranscriber` | Speech to text from the microphone |
| `Stream` | Streaming transcription input |
| `TranscriptEventListener` | Callbacks for transcript events |
| `AgentFlow` | Voice agents |
| `Dialog` | Voice agents |
| `TextToSpeech` | Speech synthesis |
| `GraphemeToPhonemizer` | Grapheme-to-phoneme conversion |
| `EmbeddingModel` | Speaker and speech embeddings |

Compute speaker or speech embeddings from a binding with `EmbeddingModel`. The details are in `references/classes.md`.

## Option groups at a glance

Open `references/options.md` to set, look up or validate an option. It covers these groups:

- Shared options, used by more than one component
- Speech-to-text options
- Text-to-speech options
- Grapheme-to-phoneme roots
- Runtime, lexicon and model path overrides
- Language feature flags
- Embedding options
- Speech clip extraction options
- Download manifest functions

Options are passed one of two ways:

- **In C:** as `moonshine_option_t` values. The struct is defined in `references/c-api.md`.
- **In the bindings:** as keyword options.

## C API at a glance

Open `references/c-api.md` when writing C or C++ code, or a new binding.

| Group | Key items |
|---|---|
| Constants | Version, model architectures, error codes, flags |
| Data structures | `moonshine_option_t`, `transcript_word_t`, `speaker_span_t`, `transcript_line_t`, `transcript_t`, `moonshine_speech_clip_t` |
| Transcriber loading and streaming | `moonshine_load_transcriber_from_files`, `moonshine_create_stream`, `moonshine_transcribe_add_audio_to_stream`, `moonshine_transcribe_stream` |
| Embeddings | `moonshine_calculate_embedding`, `moonshine_calculate_embedding_distance` |
| Speech clips | Speech clip functions (see `references/c-api.md`) |
| Text to speech | `moonshine_create_tts_synthesizer_from_files`, `moonshine_text_to_speech`, `moonshine_tts_split_utterances` |
| Grapheme to phonemes | See `references/c-api.md` |
| Model download manifests | See `references/c-api.md` |
| Memory and lifecycle | `moonshine_free_buffer`, `moonshine_free_transcriber` |

Before you use the result of any C call that returns memory, check the ownership and freeing rules in `references/c-api.md`. This topic does not list exact signatures, return types or error code values. Read them from `references/c-api.md` instead of guessing.

## Which sub-topic for which lookup

| You need… | Open |
|---|---|
| A method, callback or property of a binding class | `references/classes.md` |
| The name, value or default of an option | `references/options.md` |
| Which option overrides a model, lexicon or runtime path | `references/options.md` |
| A download manifest function | `references/options.md` |
| An error code, flag, version or model architecture constant | `references/c-api.md` |
| The fields of a transcript, word, line, speaker span or speech clip struct | `references/c-api.md` |
| Who frees a buffer or transcriber, and how | `references/c-api.md` |

## Related topics

- `references/classes.md`: The high-level classes of the language bindings: constructors, methods, events, properties.
- `references/options.md`: Every option name, value and default, for each component.
- `references/c-api.md`: The C API: constants, data structures, functions, and who owns and frees memory.
