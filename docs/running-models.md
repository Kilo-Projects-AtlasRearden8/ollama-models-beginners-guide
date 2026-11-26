# Running and Chatting with a Model

You've installed Ollama and downloaded a model. Now let's talk to it.

## Start a chat

```
ollama run qwen3:4b
```

Replace `qwen3:4b` with the name of the model you downloaded.

Type your question and press Enter. The model replies right in your terminal. That's it — you're chatting with an AI running on your own computer.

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

- The first reply after starting a model can take a few seconds while the model loads into memory. After that, replies are usually quick.
- Usually one model runs in memory at a time. Starting a new model unloads the previous one.
- Chats are not saved between sessions unless you copy them yourself.
- Works offline after the model is downloaded.

## Try it out

Here are a few things you can ask your model:

- "Summarize this article in three bullet points."
- "Write a friendly email to my landlord asking for a repair."
- "Explain how photosynthesis works, like I'm ten."
- "Help me brainstorm names for a small bakery."

When you're ready to pick your next model, see the [model selection chart](model-selection-chart.md). For common questions, check the [FAQ](faq.md).
