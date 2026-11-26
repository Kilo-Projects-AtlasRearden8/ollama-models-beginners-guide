# Installing Ollama and Your First Model

Here we go. This is where you get Ollama onto your computer and download your first model. We'll go step by step.

## Step 1: Install Ollama

1. Go to ollama.com and download Ollama for Windows, macOS, or Linux.
2. Run the installer and follow the prompts. It's like installing any other app.
3. Open a terminal:
   - **Windows:** Command Prompt or PowerShell
   - **macOS:** Terminal (press Command+Space, type "Terminal", press Enter)
   - **Linux:** your terminal application
4. Type this and press Enter:

   ```
   ollama --version
   ```

   You should see a version number (for example, `ollama version is 0.40.14`). That means Ollama is installed and ready.

If you don't see a version number, make sure Ollama finished installing and try opening a new terminal window.

## Step 2: Download (pull) a model

1. In the terminal, type:

   ```
   ollama pull qwen3:4b
   ```

   Replace `qwen3:4b` with any model name you chose from the library.

2. Wait for the download to finish. A 4B model is usually 2–3 GB, so this can take several minutes on a typical connection. You'll see a progress bar as it downloads.

3. When it is done, you'll see a success message. The model is now saved on your computer.

## Step 3: Confirm it is installed

```
ollama list
```

You should see your model in the list, along with its size and when you downloaded it.

## Tips

- You can pause and resume downloads — Ollama picks up where it left off if your connection drops.
- No account or login is ever required.
- Each model takes roughly its size in disk space. Plan for about 2–4 GB per model.

## Where to go next

Now that you have a model, see [Running Models](running-models.md) to start chatting with it.
