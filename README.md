# Melon

> My own Alexa. She only repeats what you say.

Melon listens to the microphone, understands your words and says them back to you. That is all. She is basically a parrot with an internet connection.

In my head it was the start of a voice assistant that would conquer the world. It stopped before line 20.

## Try it

You need a microphone, `mpg123` and `portaudio`.

```sh
uv run --no-project --python 3.11 --with-requirements requirements.txt melon.py
```

## What changed since then

- `gTTS` changed the order of its parameters, so the language now has a name.
- Melon now plays the file that she records. Before, she saved `melon.mp3` and played `audio.mp3`.
- I added `requirements.txt`.

The first commit is the code as I wrote it, without keys and personal data. The second commit is the small push that it needed to start again.

## Vintage code, handle with care

I wrote this in 2020, when I was a kid with a lot of enthusiasm and very little experience.
No AI, no autocomplete that thinks for you: only me, a search engine and too many `print()`.

It is not perfect. There are strange names, brave decisions and comments that I would not write today.
But every line was typed by hand, and today almost nobody does that anymore.
So I keep it like an old vinyl record: it crackles a bit, and that is why it is beautiful.
