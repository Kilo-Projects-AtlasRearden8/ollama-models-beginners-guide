# Installing Ollama and Your First Model

## Step 1: Install Ollama

1. Go to ollama.com and download Ollama for Windows, macOS, or Linux.
2. Run the installer and follow the prompts.
3. Open a terminal:
   - Windows: Command Prompt or PowerShell
   - macOS: Terminal
   - Linux: your terminal application
4. Type `ollama --version` and press Enter. You should see a version number — that means Ollama is installed.

## Step 2: Download (pull) a model

1. In the terminal, type:

   ```
   ollama pull qwen3:4b
   ```

   Replace `qwen3:4b` with any model name you chose from the library.

2. Wait for the download to finish. A 4B model is usually 2–3 GB, so this can take several minutes on a typical connection.

3. When it is done, you will see a success message.

## Step 3: Confirm it is installed

```
ollama list
```

You should see your model in the list.

## Tips

- You can pause and resume downloads — Ollama picks up where it left off.
- No account or login is ever required.
- Each model takes roughly its size in disk space (2–4 GB per model is a good planning number).

## Where to go next

See [Running Models](running-models.md) to start chatting.
