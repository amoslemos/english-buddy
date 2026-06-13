# English Buddy 📚 — Advanced English Vocabulary Game

My final project for **Code in Place (CIP6)**.

**English Buddy** is a graphical Python game (tkinter) that helps you learn and test
advanced English vocabulary. Every word comes with a **hand-coded illustration drawn
with depth** — gradient skies, shadows, light-and-shade layers and reflections — plus
its translation, a definition and an example sentence.

The game has **three progressive difficulty levels** and a study mode.

| Mode | What you do |
|------|-------------|
| 📖 **Flashcards** | Study all 22 words: illustration + word + translation + definition + example sentence. |
| 🟢 **Quiz · Easy** | See the picture and pick the right word (multiple choice). |
| 🟠 **Quiz · Medium** | Harder words, shown with the picture **and a definition** (multiple choice). |
| 🔴 **Quiz · Hard** | Abstract terms and actions (e.g. *navigate, perseverance, illuminate*) with a symbolic illustration. **Type the word** from a pattern with missing letters (`P E _ _ E V _ _ _ _ _ _`), with a **Hint** button that reveals a letter. |

## Screenshots

| Flashcards (study) | Hard mode (fill the letters) |
|---|---|
| ![Flashcard](docs/screenshot_flashcard.png) | ![Hard mode](docs/screenshot_hard.png) |

## How to run

You only need Python (tkinter is included with it):

```bash
python english_buddy.py
```

## How it works

- **Illustrations:** each scene is drawn from scratch on a `tkinter` Canvas. Since
  tkinter has no gradients, `vgrad()` fakes them by interpolating hex colours across
  many thin bands; `shadow()` and highlight layers add depth.
- **Data:** a list of dictionaries holds every word with its level, translation,
  definition, example sentence and its own draw function.
- **Game flow:** the app swaps "screens" inside one window (menu → level select →
  quiz → results), tracks the score, and gives instant green/red feedback.

## Concepts used (Code in Place)

Functions & decomposition, lists, dictionaries, loops, conditionals, the `random`
and `math` modules, graphics with the tkinter Canvas, and event-driven UI (buttons,
text entry, key bindings).

## Vocabulary (22 words)

- **Easy:** Lighthouse, Hourglass, Compass, Umbrella, Telescope, Anchor, Cactus,
  Volcano, Windmill, Sailboat
- **Medium:** Summit, Harvest, Lantern, Bridge, Comet, Blossom
- **Hard:** Navigate, Illuminate, Perseverance, Reflection, Solitude, Tempest

---

Made with ❤️ for the Code in Place final project.
