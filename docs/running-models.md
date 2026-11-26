# Running and Chatting with a Model

## Start a chat

```
ollama run qwen3:4b
```

Type your question and press Enter. The model replies right in your terminal.

To leave the chat, type `/bye` and press Enter, or press Ctrl+D.

## Useful commands

| Command | What it does |
|---------|--------------|
| `ollama run <name>` | Start chatting with a model |
| `ollama list` | See installed models |
| `ollama pull <name>` | Download a new model |
| `ollama rm <name>` | Remove a model to free space |
| `ollama ps` | See which models are running in memory |

## Tips

- The first reply after starting a model can take a few seconds while the model loads into memory.
- Usually one model runs in memory at a time. Starting a new model unloads the previous one.
- Chats are not saved between sessions unless you copy them yourself.
- Works offline after the model is downloaded.

## Where to go next

See the [model selection chart](model-selection-chart.md) to pick your next model, or the [FAQ](faq.md) for common questions.
